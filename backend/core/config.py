import os
import requests
from typing import List
from .models import PathStep, CourseRecommendation

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def generate_explanation(
    resume_skills: List[str],
    missing_skills: List[str],
    learning_path: List[PathStep],
    courses: List[CourseRecommendation]
) -> str:
    \"\"\"
    Calls OpenRouter API using mistralai/mistral-7b-instruct
    to explain the customized roadmap.
    \"\"\"
    if not OPENROUTER_API_KEY:
        return "Explanation omitted: OPENROUTER_API_KEY is not configured."
        
    prompt = (
        f"A user has the following skills: {', '.join(resume_skills)}.\n"
        f"They are missing these skills for a target job: {', '.join(missing_skills)}.\n"
        f"The proposed learning path is: {', '.join([p.skill for p in learning_path])}.\n"
        "Please provide a short encouraging paragraph explaining why this path is recommended."
    )
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "mistralai/mistral-7b-instruct",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }
    
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Could not generate explanation from LLM: {str(e)}"
