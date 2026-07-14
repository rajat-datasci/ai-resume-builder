"""
job_search.py

Phase 3 - AI Job Search module.

NOTE ON DATA SOURCE:
For this project, job search runs against a realistic
mock dataset styled after LinkedIn job listings, with the same fields a real
integration would return (title, company, location, apply link, etc.).

To swap in a real data source later, we can replace `MOCK_JOBS` and `search_jobs()`
internals with a call to a legitimate job-search API such as Adzuna, JSearch
(RapidAPI), or Jooble, keeping the same return shape.
"""

import re
from typing import List, Dict, Optional

MOCK_JOBS: List[Dict] = [
    {
        "title": "Junior Data Scientist",
        "company": "TechNova Analytics",
        "location": "Delhi, India",
        "experience": "0-1 years",
        "apply_link": "https://www.linkedin.com/jobs/view/example-1",
        "description": "Python, SQL, Scikit-learn, Pandas, NumPy, data visualization, ML fundamentals, Git.",
    },
    {
        "title": "ML Engineer - Entry Level",
        "company": "DataForge Solutions",
        "location": "Bengaluru, India",
        "experience": "0-2 years",
        "apply_link": "https://www.linkedin.com/jobs/view/example-2",
        "description": "TensorFlow, PyTorch, deep learning, model deployment, REST APIs, cloud (AWS/GCP).",
    },
    {
        "title": "GenAI / LLM Engineer (Fresher)",
        "company": "PromptWorks AI",
        "location": "Remote, India",
        "experience": "0-1 years",
        "apply_link": "https://www.linkedin.com/jobs/view/example-3",
        "description": "LangChain, CrewAI, prompt engineering, LLM integration, Python, FastAPI.",
    },
    {
        "title": "Data Analyst",
        "company": "InsightEdge Corp",
        "location": "Gurugram, India",
        "experience": "0-1 years",
        "apply_link": "https://www.linkedin.com/jobs/view/example-4",
        "description": "SQL, Excel, Power BI, data visualization, Python, business reporting.",
    },
    {
        "title": "Associate Data Scientist",
        "company": "Quantify Labs",
        "location": "Delhi, India",
        "experience": "1-2 years",
        "apply_link": "https://www.linkedin.com/jobs/view/example-5",
        "description": "Scikit-learn, statistics, A/B testing, SQL, Python, model evaluation metrics.",
    },
    {
        "title": "NLP Engineer - Fresher",
        "company": "LinguaTech Systems",
        "location": "Hyderabad, India",
        "experience": "0-1 years",
        "apply_link": "https://www.linkedin.com/jobs/view/example-6",
        "description": "NLP, multilingual text processing, TF-IDF, transformers, Python, Streamlit deployment.",
    },
    {
        "title": "Machine Learning Intern",
        "company": "NextGen AI Labs",
        "location": "Remote, India",
        "experience": "Internship",
        "apply_link": "https://www.linkedin.com/jobs/view/example-7",
        "description": "Python, Pandas, NumPy, Scikit-learn, Jupyter, exploratory data analysis.",
    },
    {
        "title": "Backend Engineer - Python",
        "company": "CloudPeak Systems",
        "location": "Delhi, India",
        "experience": "0-2 years",
        "apply_link": "https://www.linkedin.com/jobs/view/example-8",
        "description": "FastAPI, Flask, REST APIs, SQL, Git, cloud deployment, microservices.",
    },
]


def _tokenize(text: str) -> set:
    return set(re.findall(r"[a-zA-Z][a-zA-Z0-9+.#]*", text.lower()))


def _match_score(job: Dict, resume_text: str, job_description_text: str) -> float:
    """
    Simple, explainable keyword-overlap match score (0-100).
    Combines resume keywords and target-job-description keywords against
    each mock job's description to rank relevance.
    """
    source_tokens = _tokenize(resume_text) | _tokenize(job_description_text)
    job_tokens = _tokenize(job["title"] + " " + job["description"])

    if not job_tokens:
        return 0.0

    overlap = source_tokens & job_tokens
    score = (len(overlap) / len(job_tokens)) * 100
    return round(min(score, 100.0), 1)


def search_jobs(
    resume_text: str,
    job_description_text: str,
    location: Optional[str] = None,
    experience: Optional[str] = None,
) -> List[Dict]:
    """
    Returns mock jobs ranked by relevance to the resume/job description,
    optionally filtered by location and experience level.
    """
    results = []
    for job in MOCK_JOBS:
        if location and location.lower() not in job["location"].lower():
            continue
        if experience and experience.lower() not in job["experience"].lower():
            continue

        scored_job = dict(job)
        scored_job["match_score"] = _match_score(job, resume_text, job_description_text)
        results.append(scored_job)

    results.sort(key=lambda j: j["match_score"], reverse=True)
    return results
