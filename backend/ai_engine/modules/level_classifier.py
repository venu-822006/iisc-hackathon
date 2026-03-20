"""
Level Classifier – infers candidate seniority level.
"""
from typing import List

LEVEL_RULES = {
    "Junior":    (0, 5),
    "Mid-Level": (5, 12),
    "Senior":    (12, 20),
    "Principal": (20, 999),
}


def classify_level(skills: List[str]) -> str:
    """
    Simple heuristic: classify by number of distinct skills.
    Replace with an LLM prompt (see core/prompts.py → LEVEL_CLASSIFICATION_PROMPT).
    """
    count = len(set(s.lower() for s in skills))
    for level, (low, high) in LEVEL_RULES.items():
        if low <= count < high:
            return level
    return "Mid-Level"
