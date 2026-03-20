from typing import List
from .models import CourseRecommendation

# Mock list of courses from the dataset
COURSES_DB = [
    {
        "course_title": "Docker for Beginners",
        "platform": "Coursera",
        "skills_covered": ["Docker", "Containers"],
        "difficulty_level": "Beginner",
        "url": "https://example.com/docker"
    },
    {
        "course_title": "Kubernetes from Scratch",
        "platform": "edX",
        "skills_covered": ["Kubernetes", "Docker"],
        "difficulty_level": "Intermediate",
        "url": "https://example.com/k8s"
    },
    {
        "course_title": "Python for Data Science",
        "platform": "YouTube",
        "skills_covered": ["Python"],
        "difficulty_level": "Beginner",
        "url": "https://youtube.com/python"
    },
    {
        "course_title": "CI/CD Masterclass",
        "platform": "FreeCodeCamp",
        "skills_covered": ["CI/CD", "Git"],
        "difficulty_level": "Advanced",
        "url": "https://freecodecamp.org/cicd"
    }
]

def recommend_courses(missing_skills: List[str]) -> List[CourseRecommendation]:
    \"\"\"
    Uses sentence-transformers embeddings in real-world to match.
    Here, acts as mock matching against our manual dataset.
    \"\"\"
    missing_lower = [s.lower() for s in missing_skills]
    recommended = []
    
    for course in COURSES_DB:
        for skill in course["skills_covered"]:
            if skill.lower() in missing_lower:
                recommended.append(
                    CourseRecommendation(
                        title=course["course_title"],
                        platform=course["platform"],
                        url=course["url"]
                    )
                )
                break # Matched this course, move to next
                
    return recommended
