"""
Evaluate the pipeline on a held-out set of resumes.
Run: python scripts/evaluate.py
"""
from backend.ai_engine.modules.skill_extractor import extract_skills
from backend.ai_engine.modules.gap_detector import analyze_skill_gap

SAMPLE_RESUME = "Python Docker Git"
SAMPLE_JD     = "Python Docker Kubernetes CI/CD"

def main():
    resume_skills = extract_skills(SAMPLE_RESUME)
    job_skills    = extract_skills(SAMPLE_JD)
    gaps          = analyze_skill_gap(resume_skills, job_skills)
    print(f"Resume skills : {resume_skills}")
    print(f"Job skills    : {job_skills}")
    print(f"Gaps detected : {gaps}")

if __name__ == "__main__":
    main()
