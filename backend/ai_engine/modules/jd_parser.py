"""
JD Parser – extracts structured data from job description text.
"""
from typing import List


def parse_jd(jd_text: str) -> dict:
    """
    Parse a job description into structured fields.
    Returns a dict with: title, required_skills, preferred_skills, experience_level.
    """
    # TODO: replace with LLM-based structured extraction via core/prompts.py
    return {
        "title": "Unknown",
        "required_skills": [],
        "preferred_skills": [],
        "experience_level": "Mid-Level",
        "raw_text": jd_text,
    }
