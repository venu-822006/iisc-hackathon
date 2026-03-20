from fastapi import FastAPI, Depends, UploadFile, File, Form, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from .database import connect_to_mongo, close_mongo_connection, get_database
from .auth import authenticate_user, create_access_token, get_current_user
from .models import UserCreate, UserLogin, Token, AnalysisResponse
from .resume_parser import parse_resume
from .skill_extractor import extract_skills
from .gap_engine import analyze_skill_gap
from .path_engine import generate_learning_path
from .course_recommender import recommend_courses
from .llm_service import generate_explanation

app = FastAPI(title="AI Adaptive Onboarding Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_db_client():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_db_client():
    await close_mongo_connection()

@app.post("/api/auth/signup", response_model=Token)
async def signup(user: UserCreate):
    from .auth import create_user
    db = get_database()
    new_user = await create_user(db, user)
    if not new_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    access_token = create_access_token(data={"sub": new_user["email"]})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/auth/login", response_model=Token)
async def login(user: UserLogin):
    db = get_database()
    authenticated_user = await authenticate_user(db, user.email, user.password)
    if not authenticated_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": authenticated_user["email"]})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/analyze", response_model=AnalysisResponse)
async def analyze_skills(
    job_description: str = Form(...),
    resume: UploadFile = File(...),
    current_user: dict = Depends(get_current_user)
):
    try:
        # 1. Parse Resume
        resume_text = await parse_resume(resume)
        
        # 2. Extract Skills
        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)
        
        # 3. & 4. Skill Gap Analysis
        missing_skills = analyze_skill_gap(resume_skills, job_skills)
        
        # 5. Learning Path Generation
        learning_path = generate_learning_path(missing_skills)
        
        # 6. Course Recommendation
        recommended_courses = recommend_courses(missing_skills)
        
        # 7. LLM Explanation
        explanation = generate_explanation(resume_skills, missing_skills, learning_path, recommended_courses)
        
        # Save to analysis history
        db = get_database()
        analysis_record = {
            "user_id": current_user["_id"],
            "resume_filename": resume.filename,
            "skills_detected": resume_skills,
            "missing_skills": missing_skills,
            "learning_path": learning_path,
            "recommended_courses": [c.dict() for c in recommended_courses],
            "explanation": explanation
        }
        await db.analysis_history.insert_one(analysis_record)
        
        return AnalysisResponse(
            resume_skills=resume_skills,
            missing_skills=missing_skills,
            learning_path=learning_path,
            recommended_courses=recommended_courses,
            explanation=explanation
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
