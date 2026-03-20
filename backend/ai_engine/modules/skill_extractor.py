# Stub for skill extraction using sentence-transformers
from typing import List

def extract_skills(text: str) -> List[str]:
    \"\"\"
    Extracts skills from text.
    In a real implementation, this would use sentence-transformers
    to match phrases against the O*NET dataset.
    
    For now, return a mock list of extracted skills.
    \"\"\"
    text_lower = text.lower()
    extracted = []
    
    # Mock some basic skill matching
    possible_skills = ["python", "git", "docker", "kubernetes", "ci/cd", "fastapi", "mongodb", "javascript", "css", "html"]
    for skill in possible_skills:
        if skill in text_lower:
            extracted.append(skill.capitalize() if len(skill) > 3 else skill.upper())
            
    return list(set(extracted))
