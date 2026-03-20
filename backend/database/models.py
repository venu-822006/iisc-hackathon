from pydantic import BaseModel, EmailStr
from typing import List, Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class CourseRecommendation(BaseModel):
    title: str
    platform: str
    url: str

class PathStep(BaseModel):
    skill: str

class AnalysisResponse(BaseModel):
    resume_skills: List[str]
    missing_skills: List[str]
    learning_path: List[PathStep]
    recommended_courses: List[CourseRecommendation]
    explanation: str
