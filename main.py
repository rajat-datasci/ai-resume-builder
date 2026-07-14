"""
main.py

Standalone CLI entry point for Phase 1. Reads the input files, runs the
CrewAI crew, and saves the three output documents.
"""

import os
from dotenv import load_dotenv

load_dotenv()

from crew import run_resume_crew  


def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main():
    student_profile = read_file(os.path.join("inputs", "student_profile.txt"))
    job_description = read_file(os.path.join("inputs", "job_description.txt"))

    print("Running AI Resume Builder crew... (this calls the LLM 3 times, may take 30-90s)")
    results = run_resume_crew(student_profile, job_description)

    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "resume.md"), "w", encoding="utf-8") as f:
        f.write(results["resume"])
    with open(os.path.join("output", "ats_report.md"), "w", encoding="utf-8") as f:
        f.write(results["ats_report"])
    with open(os.path.join("output", "improvement_plan.md"), "w", encoding="utf-8") as f:
        f.write(results["improvement_plan"])

    print("Done! Check the output/ folder for resume.md, ats_report.md, improvement_plan.md")


if __name__ == "__main__":
    main()
