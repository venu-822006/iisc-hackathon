# iisc-hackathon
# AI Adaptive Onboarding Engine

A secure full-stack web application that analyzes a user's resume against a job description and generates a personalized learning roadmap to close skill gaps.

## Features

- **Authentication**: JWT-based auth with OAuth (Google, GitHub) stubs.
- **Backend AI Pipeline**: Resume parsing, skill gap analysis, and learning path generation using O*NET dependency graph.
- **Dynamic Course Recommendation**: Embeddings-based matching to recommend courses for missing skills.
- **LLM Explanation**: Leveraging OpenRouter API for reasoning text.
- **Frontend Dashboard**: Upload resumes, paste job descriptions, and see missing skills with visualized Learning Roadmap.
- **Data Visualizations**: Built with Chart.js showing user skill proficiencies on a radar chart.

## Project Structure
\`\`\`
ai-onboarding-engine/
├── backend/                  # FastAPI Application
├── frontend/                 # Vanilla HTML/JS/CSS client
├── data/                     # Dataset directories and mock loaders
│   ├── resume_dataset/
│   ├── job_description_dataset/
│   ├── onet_dataset/
│   ├── courses_dataset/
│   └── loader.py
├── requirements.txt          # Python dependencies
├── Dockerfile                # Docker config
├── .env.example              # Environment variables template
├── .gitignore                # Git ignores
└── README.md                 # Project documentation
\`\`\`

## Running the Application Locally

1. **Setup Environment Variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your real credentials, e.g., OPENROUTER_API_KEY
   ```

2. **Start MongoDB:**
   Make sure you have MongoDB running locally on port `27017` or update the `MONGO_URI` in `.env`.

3. **Install Dependencies and Run the Backend:**
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   uvicorn backend.main:app --reload
   ```

4. **Access the Frontend:**
   You can serve the frontend folder with any static HTTP server.
   ```bash
   cd frontend
   python -m http.server 8080
   ```
   Then open your browser to `http://localhost:8080/login.html`.

## Deployment (Docker)

```bash
docker build -t ai-onboarding-engine .
docker run -p 8000:8000 --env-file .env ai-onboarding-engine
```
