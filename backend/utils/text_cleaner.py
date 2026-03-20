"""
Utility: text cleaning and normalisation helpers.
"""
import re


def clean_text(text: str) -> str:
    """Strip extra whitespace, special chars, and lower-case the input."""
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s\-\.\,\(\)]", "", text)
    return text.strip()


def normalize_skill(skill: str) -> str:
    """Normalise a skill label for consistent comparison."""
    return skill.strip().lower().replace("-", " ")
