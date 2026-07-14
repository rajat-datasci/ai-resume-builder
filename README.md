# AI Resume Builder — End-to-End Project

An AI-powered Resume Builder that generates ATS-friendly resumes from a student profile
and job description, evaluates them like an ATS system, suggests improvements, and
surfaces relevant job matches — with a full CrewAI multi-agent backend and a React frontend.

## Tech Stack

- **Multi-agent orchestration:** CrewAI (3 agents: Resume Writer, ATS Reviewer, Career Coach)
- **LLM provider:** Groq (free tier) via CrewAI's LiteLLM integration — swappable to OpenAI/Anthropic
- **Backend:** FastAPI (REST API)
- **Frontend:** React (Vite) with `react-markdown`, `axios`
- **CLI:** Standalone `main.py` for running Phase 1 without the API/UI

## Project Structure

```
ai_resume_builder/
├── main.py                    # CLI entry point for Phase 1
├── api.py                     # FastAPI backend (Phases 2 & 3 + bonus features)
├── agents.py                  # CrewAI agent definitions
├── tasks.py                   # CrewAI task definitions
├── crew.py                    # Crew orchestration
├── job_search.py              # Phase 3 job search module (mock dataset)
├── requirements.txt
├── .env.example
├── README.md
├── inputs/
│   ├── student_profile.txt
│   └── job_description.txt
├── output/
│   ├── resume.md
│   ├── ats_report.md
│   └── improvement_plan.md
└── resume-builder-ui/         # React frontend
    ├── src/
    │   ├── components/        # UploadForm, ResultsDashboard, JobSearch, Spinner
    │   ├── pages/              # Home
    │   ├── services/           # api.js (axios wrapper)
    │   ├── App.jsx
    │   ├── main.jsx
    │   └── index.css
    ├── index.html
    ├── vite.config.js
    ├── package-lock.json
    └── package.json
```

## Setup

### 1. Backend

```bash
cd ai_resume_builder
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env and paste your free Groq API key (https://console.groq.com/keys)
```

**Run Phase 1 only (CLI):**
```bash
python main.py
# Outputs saved to output/resume.md, output/ats_report.md, output/improvement_plan.md
```

**Run the full API (Phases 2 & 3):**
```bash
uvicorn api:app --reload --port 8000
# API docs available at http://localhost:8000/docs
```

### 2. Frontend

```bash
cd resume-builder-ui
npm install
npm run dev
# App runs at http://localhost:5173
```

Make sure the backend (`uvicorn api:app`) is running first — the frontend calls it at
`http://localhost:8000`.

## How It Works

1. **Phase 1 — CrewAI Pipeline:** Three agents run sequentially. The Resume Writer reads
   the student profile and job description and drafts an ATS-friendly resume. The ATS
   Reviewer scores that resume against the job description and produces a keyword-match
   report. The Career Coach compares both against the job description to produce a
   30-60-90 day improvement roadmap.
2. **Phase 2 — React UI:** Users upload or paste their profile and target job description,
   see a loading state while the crew runs (typically 30-90 seconds), then view the
   resume, ATS report, and improvement plan in a tabbed dashboard with download options.
3. **Phase 3 — Job Search:** Jobs are matched and ranked against the generated resume and
   job description using keyword-overlap scoring, with location/experience filters.

## Note on the Job Search Data Source

This project uses a realistic **mock dataset** styled after real LinkedIn listings (same
fields: title, company, location, experience, apply link, description) so the full
search/filter/sort/match pipeline can be demonstrated end-to-end. To go live, swap
`job_search.py`'s `MOCK_JOBS` + `search_jobs()` internals for a call to a legitimate job
board API (e.g. Adzuna, JSearch on RapidAPI, or Jooble) — the function signature and
return shape are already designed to make that a drop-in change.

## Bonus Features Implemented

- ✅ Cover Letter generation
- ✅ LinkedIn About section generation
- ✅ Interview Question generator
- ✅ Export resume to PDF (browser print) and Markdown
- ✅ Dark mode
- ✅ Drag & drop file upload
