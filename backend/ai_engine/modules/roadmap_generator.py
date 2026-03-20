from typing import List
from .models import PathStep

# Define a mock O*NET dependency graph
# Real implementation would load this from onet_dataset
DEPENDENCY_GRAPH = {
    "Kubernetes": ["Docker", "Linux"],
    "Docker": ["Linux"],
    "CI/CD": ["Git"],
    "FastAPI": ["Python", "APIs"],
    "Python": [],
    "Git": [],
    "Linux": [],
    "APIs": []
}

def generate_learning_path(missing_skills: List[str]) -> List[PathStep]:
    \"\"\"
    Given missing skills, order them based on dependencies.
    Provides a topological setup for learning sequence.
    \"\"\"
    # Simple mock ordering based on graph
    # First learn skills with no dependencies in the missing list
    path = []
    missing_set = set([s.lower() for s in missing_skills])
    added = set()
    
    # Try multiple passes to satisfy dependencies
    for _ in range(3):
        for skill in missing_skills:
            if skill in added:
                continue
            
            deps = DEPENDENCY_GRAPH.get(skill, [])
            deps_lower = [d.lower() for d in deps]
            
            # Check if all missing dependencies are already satisfied
            can_learn = True
            for d in deps_lower:
                if d in missing_set and d not in added:
                    can_learn = False
                    break
                    
            if can_learn:
                path.append(PathStep(skill=skill))
                added.add(skill.lower())
                
    # Add any remaining that couldn't be resolved
    for skill in missing_skills:
        if skill.lower() not in added:
            path.append(PathStep(skill=skill))
            added.add(skill.lower())
                
    return path
