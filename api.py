"""
api.py

FastAPI backend for Phases 2 and 3. Wraps the CrewAI pipeline (crew.py) and
the job search module (job_search.py) behind REST endpoints the React
frontend calls.
"""

import os
import asyncio
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from crew import run_resume_crew
from job_search import search_jobs
from agents import llm  

app = FastAPI(title="AI Resume Builder API", version="1.0.0")

# Allow the React dev server to call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_LAST_RESULT: dict = {}


async def _read_upload(file: Optional[UploadFile], fallback_text: Optional[str]) -> str:
    if file is not None:
        content = await file.read()
        return content.decode("utf-8", errors="ignore")
    if fallback_text:
        return fallback_text
    raise HTTPException(status_code=400, detail="Provide either a file upload or raw text.")


@app.post("/generate-resume")
async def generate_resume(
    student_profile_file: Optional[UploadFile] = File(None),
    job_description_file: Optional[UploadFile] = File(None),
    student_profile_text: Optional[str] = Form(None),
    job_description_text: Optional[str] = Form(None),
):
    """
    Accepts either uploaded .txt files or raw text fields for the student
    profile and job description, runs the 3-agent CrewAI pipeline, and
    returns the generated resume, ATS report, and improvement plan.
    """
    profile = await _read_upload(student_profile_file, student_profile_text)
    jd = await _read_upload(job_description_file, job_description_text)

    try:
        results = await asyncio.to_thread(run_resume_crew, profile, jd)
    except Exception as exc:  # surface a clean error to the frontend
        raise HTTPException(status_code=500, detail=f"Crew execution failed: {exc}")

    _LAST_RESULT["resume"] = results["resume"]
    _LAST_RESULT["ats_report"] = results["ats_report"]
    _LAST_RESULT["improvement_plan"] = results["improvement_plan"]
    _LAST_RESULT["job_description"] = jd

    return results


class JobSearchRequest(BaseModel):
    location: Optional[str] = None
    experience: Optional[str] = None


@app.post("/search-jobs")
async def search_jobs_endpoint(req: JobSearchRequest):
    """
    Phase 3 - searches the (mock) job dataset using the most recently
    generated resume and job description, ranked by relevance.
    """
    if "resume" not in _LAST_RESULT:
        raise HTTPException(
            status_code=400,
            detail="Generate a resume first via /generate-resume before searching jobs.",
        )

    jobs = search_jobs(
        resume_text=_LAST_RESULT["resume"],
        job_description_text=_LAST_RESULT["job_description"],
        location=req.location,
        experience=req.experience,
    )
    return {"jobs": jobs}


# ---------------------------------------------------------------------------
# Bonus features
# ---------------------------------------------------------------------------

@app.post("/generate-cover-letter")
async def generate_cover_letter():
    if "resume" not in _LAST_RESULT:
        raise HTTPException(status_code=400, detail="Generate a resume first.")

    prompt = (
        "Write a concise, professional cover letter (250-350 words) based on this resume "
        "and job description. Do not invent facts not present in the resume.\n\n"
        f"RESUME:\n{_LAST_RESULT['resume']}\n\n"
        f"JOB DESCRIPTION:\n{_LAST_RESULT['job_description']}"
    )
    response = await asyncio.to_thread(llm.call, messages=[{"role": "user", "content": prompt}])

    return {"cover_letter": response}


@app.post("/generate-linkedin-about")
async def generate_linkedin_about():
    if "resume" not in _LAST_RESULT:
        raise HTTPException(status_code=400, detail="Generate a resume first.")

    prompt = (
        "Write a compelling LinkedIn 'About' section (120-200 words, first person) based on "
        "this resume. Do not invent facts not present in the resume.\n\n"
        f"RESUME:\n{_LAST_RESULT['resume']}"
    )
    response = await asyncio.to_thread(llm.call, messages=[{"role": "user", "content": prompt}])

    return {"linkedin_about": response}


@app.post("/generate-interview-questions")
async def generate_interview_questions():
    if "resume" not in _LAST_RESULT:
        raise HTTPException(status_code=400, detail="Generate a resume first.")

    prompt = (
        "Based on this resume and job description, generate 8 likely interview questions "
        "(mix of technical and behavioral), each with a one-sentence hint on how to approach it.\n\n"
        f"RESUME:\n{_LAST_RESULT['resume']}\n\n"
        f"JOB DESCRIPTION:\n{_LAST_RESULT['job_description']}"
    )
    response = await asyncio.to_thread(llm.call, messages=[{"role": "user", "content": prompt}])

    return {"interview_questions": response}


@app.get("/health")
async def health():
    return {"status": "ok"}
