"""
AI Pipeline Orchestrator
========================
Coordinates: resume parsing → skill extraction → gap detection →
             level classification → roadmap generation → LLM explanation.
"""
from fastapi import UploadFile
from backend.ai_engine.modules.resume_parser import parse_resume
from backend.ai_engine.modules.skill_extractor import extract_skills
from backend.ai_engine.modules.gap_detector import analyze_skill_gap
from backend.ai_engine.modules.roadmap_generator import generate_learning_path
from backend.ai_engine.modules.feedback_loop import recommend_courses
from backend.core.config import generate_explanation
from backend.database.models import AnalysisResponse


async def run_pipeline(resume: UploadFile, jd_text: str) -> AnalysisResponse:
    """
    End-to-end AI pipeline.

    Args:
        resume:  Uploaded resume file object
        jd_text: Raw job description text

    Returns:
        AnalysisResponse with skills, gaps, roadmap, courses, and explanation.
    """
    # Step 1 – Parse resume
    resume_text = await parse_resume(resume)

    # Step 2 – Extract skills from both documents
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(jd_text)

    # Step 3 – Identify skill gaps
    missing_skills = analyze_skill_gap(resume_skills, job_skills)

    # Step 4 – Generate ordered learning path
    learning_path = generate_learning_path(missing_skills)

    # Step 5 – Recommend courses
    recommended_courses = recommend_courses(missing_skills)

    # Step 6 – Get LLM narrative explanation
    explanation = generate_explanation(
        resume_skills, missing_skills, learning_path, recommended_courses
    )

    return AnalysisResponse(
        resume_skills=resume_skills,
        missing_skills=missing_skills,
        learning_path=learning_path,
        recommended_courses=recommended_courses,
        explanation=explanation,
    )
