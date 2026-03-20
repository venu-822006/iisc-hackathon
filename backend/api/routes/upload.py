"""
API Route: /api/upload
Handles resume and job description file uploads.
"""
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from backend.ai_engine.modules.resume_parser import parse_resume

router = APIRouter(prefix="/api/upload", tags=["upload"])


@router.post("/resume")
async def upload_resume(resume: UploadFile = File(...)):
    """Upload and parse a resume file (.pdf / .docx / .txt)."""
    text = await parse_resume(resume)
    return {"filename": resume.filename, "characters": len(text), "preview": text[:300]}


@router.post("/job-description")
async def upload_job_description(jd_text: str = Form(...)):
    """Accept raw job description text."""
    if not jd_text.strip():
        raise HTTPException(status_code=400, detail="Job description cannot be empty.")
    return {"characters": len(jd_text), "preview": jd_text[:300]}
