# AI Adaptive Onboarding Engine

> Upload a resume and a job description; the engine finds the skill gaps and builds a personalised, dependency-aware learning roadmap with course recommendations and a transparent reasoning trace.

Built for the IISc hackathon.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-TypeScript-61DAFB?logo=react&logoColor=black)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)

## Features

- **Resume and JD parsing** into structured skills
- **Skill-gap detection** and proficiency-level classification
- **Learning-path generation** over an O\*NET skill-dependency graph
- **Embedding-based course matching** with a vector store
- **LLM explanations** through OpenRouter, plus a **reasoning trace** for every recommendation
- **Dashboard** with skill-gap graph, timeline roadmap and progress tracker
- JWT authentication (Google / GitHub OAuth stubs)

## Architecture

```mermaid
flowchart LR
    UI[React dashboard] -->|upload resume + JD| API[FastAPI]
    API --> P[AI pipeline]
    P --> R[resume / JD parsers]
    P --> G[gap detector + level classifier]
    P --> V[(Vector store: courses)]
    P --> RM[roadmap generator]
    P --> L[LLM explanation - OpenRouter]
    API --> DB[(MongoDB)]
```

## Project structure

```
iisc-hackathon/
├── backend/
│   ├── api/               # FastAPI app, routes (analyze, roadmap, upload), middleware
│   ├── ai_engine/         # pipeline.py, reasoning_trace.py, modules/ (parsers, gap detector, roadmap, ...)
│   ├── core/              # config, constants, prompts
│   ├── database/          # Mongo connection, models, CRUD
│   ├── vector_store/      # embeddings index
│   ├── knowledge_base/    # skills / courses data
│   └── utils/
├── frontend/              # React + Vite + TypeScript (legacy_vanilla/ = first prototype)
├── data/                  # dataset loaders
├── scripts/               # ingest_data.py, build_vector_db.py, evaluate.py
├── tests/                 # test_api.py, test_logic.py, test_pipeline.py
├── docs/                  # demo script
├── docker-compose.yml
└── .env.example
```

## Getting started

```bash
cp .env.example .env              # add OPENROUTER_API_KEY and MONGO_URI
docker-compose up --build         # API :8000, frontend :5173, MongoDB
```

Without Docker:

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python scripts/ingest_data.py && python scripts/build_vector_db.py

cd frontend && npm install && npm run dev
```

Run the tests with `pytest tests/`.

## Status

The backend was refactored from a flat layout into `api/`, `ai_engine/`, `core/` and `database/`. `backend/api/main.py` and the `Dockerfile` start command still reference the old module names, so the API entry point needs re-wiring to the new packages before `docker-compose up` will serve requests.
