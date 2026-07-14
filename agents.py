"""
agents.py

Defines the three CrewAI agents used in the AI Resume Builder pipeline:
1. Resume Writer - crafts an ATS-friendly resume tailored to the job description.
2. ATS Reviewer - scores the resume against the job description like an ATS system.
3. Career Coach - identifies skill gaps and produces an improvement roadmap.
"""

import os
from crewai import Agent, LLM

# ---------------------------------------------------------------------------
# LLM configuration
# ---------------------------------------------------------------------------
# Uses Groq's free-tier API via LiteLLM (CrewAI's underlying LLM router).
# ---------------------------------------------------------------------------
import crewai.llms.cache as _crewai_cache
_crewai_cache.mark_cache_breakpoint = lambda msg: msg

llm = LLM(
    model=os.getenv("MODEL_NAME", "groq/llama-3.3-70b-versatile"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3,
    drop_params=True,
)


def get_resume_writer_agent() -> Agent:
    return Agent(
        role="Senior Resume Writer",
        goal=(
            "Write a concise, ATS-friendly, achievement-oriented resume in Markdown "
            "that is tailored to the given job description, using only information "
            "present in the student's profile."
        ),
        backstory=(
            "You are a professional resume writer with 10+ years of experience helping "
            "early-career candidates land interviews at tech companies. You know exactly "
            "how Applicant Tracking Systems parse resumes, and you write tight, "
            "quantified bullet points using strong action verbs. You never invent "
            "experience, skills, or numbers that are not present in the candidate's "
            "profile — you only rephrase, reorganize, and emphasize what's already there."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )


def get_ats_reviewer_agent() -> Agent:
    return Agent(
        role="ATS Compliance Reviewer",
        goal=(
            "Evaluate how well the generated resume matches the job description the way "
            "an Applicant Tracking System would, and produce a structured report with a "
            "numeric score, keyword match analysis, strengths, and weaknesses."
        ),
        backstory=(
            "You are an expert in Applicant Tracking System behavior and technical "
            "recruiting. You have reviewed thousands of resumes against job descriptions "
            "and know exactly which keywords, formatting choices, and structural elements "
            "help or hurt a resume's ATS score. You are objective, specific, and always "
            "back up your score with concrete evidence from the resume text."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )


def get_career_coach_agent() -> Agent:
    return Agent(
        role="Career Coach",
        goal=(
            "Identify the skill and experience gaps between the candidate's profile and "
            "the job description, and produce a practical, prioritized improvement plan "
            "with missing skills, recommended certifications, and a realistic roadmap."
        ),
        backstory=(
            "You are a career coach who specializes in helping students and freshers "
            "break into data science and software roles. You give direct, actionable "
            "advice — no generic fluff — and you always tie recommendations back to the "
            "specific job description the candidate is targeting."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )
