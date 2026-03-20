"""Tests for the AI pipeline end-to-end."""
import pytest
from unittest.mock import AsyncMock, MagicMock

def test_pipeline_imports():
    from backend.ai_engine.modules.skill_extractor import extract_skills
    from backend.ai_engine.modules.gap_detector import analyze_skill_gap
    assert callable(extract_skills)
    assert callable(analyze_skill_gap)

def test_gap_detection():
    from backend.ai_engine.modules.gap_detector import analyze_skill_gap
    resume = ["Python", "Git"]
    job    = ["Python", "Git", "Docker"]
    gaps   = analyze_skill_gap(resume, job)
    assert "Docker" in gaps

def test_skill_extraction_basic():
    from backend.ai_engine.modules.skill_extractor import extract_skills
    skills = extract_skills("I have experience with Python and Docker")
    assert any(s.lower() in ["python", "docker"] for s in skills)
