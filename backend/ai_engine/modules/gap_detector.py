from typing import List

def analyze_skill_gap(resume_skills: List[str], job_skills: List[str]) -> List[str]:
    \"\"\"
    Compare resume skills against job requirements.
    Return a list of missing skills that are in job_skills but not in resume_skills.
    \"\"\"
    resume_set = set([s.lower() for s in resume_skills])
    job_set = set([s.lower() for s in job_skills])
    
    missing = list(job_set - resume_set)
    
    # Capitalize for display
    return [s.capitalize() if len(s) > 3 else s.upper() for s in missing]
