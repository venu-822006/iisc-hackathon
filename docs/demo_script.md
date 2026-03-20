# AI Adaptive Onboarding Engine – Demo Script

## Demo Flow (~5 minutes)

### 1. Upload (0:00 – 1:00)
- Navigate to `/upload`
- Upload a sample `.pdf` resume from `datasets/resumes/`
- Paste a sample JD from `datasets/job_descriptions/`
- Click **"Analyse Skills"**

### 2. Dashboard (1:00 – 2:30)
- Show **Skill Gap Graph** (green = have, red = missing)
- Open **Reasoning Panel** — explain *why* this roadmap was generated
- Point out **Progress Tracker**

### 3. Roadmap (2:30 – 4:00)
- Navigate to `/roadmap`
- Walk through the **Timeline Roadmap** left-to-right
- Click a course link to show external resource integration

### 4. API (4:00 – 5:00)
- `curl -X POST http://localhost:8000/api/analyze/ -F "resume=@sample.pdf" -F "job_description=..."`
- Show JSON response with `resume_skills`, `missing_skills`, `learning_path`, `explanation`

---

## Key Talking Points
- **Reasoning Trace** → transparency / explainability
- **Knowledge Base grounding** → `course_catalog.json`, `skill_taxonomy.json`
- **Vector Search** → FAISS + ChromaDB for semantic skill matching
- **LLM Integration** → OpenRouter / Mistral for human-readable explanation
