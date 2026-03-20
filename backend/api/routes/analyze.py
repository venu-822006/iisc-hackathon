"""
API Route: /api/analyze
Runs the full AI pipeline: parse → extract → gap → roadmap → LLM.
"""
from fastapi import APIRouter, UploadFile, File, Form, Depends
from backend.ai_engine.pipeline import run_pipeline
from backend.database.models import AnalysisResponse

router = APIRouter(prefix="/api/analyze", tags=["analyze"])


@router.post("/", response_model=AnalysisResponse)
async def analyze(
    job_description: str = Form(...),
    resume: UploadFile = File(...),
):
    """
    Full pipeline endpoint:
    resume + JD → skill gap → roadmap → course recommendations → LLM explanation.
    """
    result = await run_pipeline(resume=resume, jd_text=job_description)
    return result
