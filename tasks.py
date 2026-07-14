"""
tasks.py

Defines the three CrewAI tasks — one per agent — and wires up how their
outputs feed into each other (resume -> ATS report -> improvement plan).
"""

from crewai import Task


def get_resume_writing_task(agent, student_profile: str, job_description: str) -> Task:
    return Task(
        description=(
            "Using ONLY the information in the STUDENT PROFILE below, write an "
            "ATS-friendly resume in clean Markdown, tailored to the JOB DESCRIPTION.\n\n"
            "Rules:\n"
            "- Do not invent skills, projects, numbers, or experience not present in the profile.\n"
            "- Reorder and rephrase existing content to emphasize what's relevant to the job.\n"
            "- Use strong action verbs and quantify achievements wherever numbers are available.\n"
            "- Use standard resume sections: Contact, Summary, Skills, Projects, Education, "
            "Certifications, Achievements.\n"
            "- Keep it to roughly one page equivalent (400-600 words).\n"
            "- Avoid tables, columns, images, or special characters that break ATS parsing.\n\n"
            f"STUDENT PROFILE:\n{student_profile}\n\n"
            f"JOB DESCRIPTION:\n{job_description}"
        ),
        expected_output=(
            "A complete resume in Markdown format with clear section headings "
            "(## Summary, ## Skills, ## Projects, ## Education, ## Certifications, ## Achievements)."
        ),
        agent=agent,
        output_file="output/resume.md",
    )


def get_ats_review_task(agent, job_description: str, resume_task: Task) -> Task:
    return Task(
        description=(
            "Review the resume produced by the previous task against the JOB DESCRIPTION "
            "below as if you were an Applicant Tracking System combined with a technical "
            "recruiter.\n\n"
            "Produce a report in Markdown with these exact sections:\n"
            "1. ## ATS Score (a single number out of 100, with one sentence justifying it)\n"
            "2. ## Keyword Match Analysis (a table of key job-description keywords, "
            "whether they appear in the resume, Yes/No)\n"
            "3. ## Strengths (bulleted list, specific to this resume)\n"
            "4. ## Weaknesses (bulleted list, specific to this resume)\n\n"
            f"JOB DESCRIPTION:\n{job_description}"
        ),
        expected_output=(
            "A Markdown ATS report containing an ATS Score, a Keyword Match Analysis table, "
            "a Strengths list, and a Weaknesses list."
        ),
        agent=agent,
        context=[resume_task],
        output_file="output/ats_report.md",
    )


def get_improvement_plan_task(agent, job_description: str, resume_task: Task, ats_task: Task) -> Task:
    return Task(
        description=(
            "Using the resume and the ATS report from the previous tasks, and comparing "
            "them against the JOB DESCRIPTION below, produce an improvement plan in "
            "Markdown with these exact sections:\n"
            "1. ## Missing Skills (skills required or preferred by the job that the "
            "candidate does not currently have)\n"
            "2. ## Recommended Certifications (2-4 specific, realistic certifications or "
            "courses that would close the gap)\n"
            "3. ## 30-60-90 Day Roadmap (a prioritized, actionable roadmap the candidate "
            "can follow to become a stronger fit for this role)\n\n"
            f"JOB DESCRIPTION:\n{job_description}"
        ),
        expected_output=(
            "A Markdown improvement plan with Missing Skills, Recommended Certifications, "
            "and a 30-60-90 Day Roadmap."
        ),
        agent=agent,
        context=[resume_task, ats_task],
        output_file="output/improvement_plan.md",
    )
