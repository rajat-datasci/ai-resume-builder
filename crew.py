"""
crew.py

Wires the three agents and three tasks into a single sequential CrewAI Crew,
and exposes a single `run_resume_crew()` function the FastAPI backend (and
main.py) call to execute the full pipeline.
"""

import os
from crewai import Crew, Process

from agents import get_resume_writer_agent, get_ats_reviewer_agent, get_career_coach_agent
from tasks import get_resume_writing_task, get_ats_review_task, get_improvement_plan_task


def run_resume_crew(student_profile: str, job_description: str) -> dict:
    """
    Runs the full 3-agent crew and returns a dict with the three generated
    documents. Also writes them to the output/ folder.
    """
    os.makedirs("output", exist_ok=True)

    resume_writer = get_resume_writer_agent()
    ats_reviewer = get_ats_reviewer_agent()
    career_coach = get_career_coach_agent()

    resume_task = get_resume_writing_task(resume_writer, student_profile, job_description)
    ats_task = get_ats_review_task(ats_reviewer, job_description, resume_task)
    improvement_task = get_improvement_plan_task(career_coach, job_description, resume_task, ats_task)

    crew = Crew(
        agents=[resume_writer, ats_reviewer, career_coach],
        tasks=[resume_task, ats_task, improvement_task],
        process=Process.sequential,
        verbose=True,
    )

    crew.kickoff()

    return {
        "resume": resume_task.output.raw if resume_task.output else "",
        "ats_report": ats_task.output.raw if ats_task.output else "",
        "improvement_plan": improvement_task.output.raw if improvement_task.output else "",
    }
