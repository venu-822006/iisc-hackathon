"""
LLM Prompt Templates
====================
All prompts used across the AI pipeline are defined here so they can be
version-controlled, reviewed, and iterated on independently of the code.
"""

# ── Skill-gap explanation prompt ──────────────────────────────────────────────
ROADMAP_EXPLANATION_PROMPT = """
You are an expert career coach and learning advisor.

A candidate has submitted their resume and a target job description.
Here is the analysis:

**Skills the candidate already has:** {resume_skills}
**Skills required by the job (gaps):** {missing_skills}
**Recommended learning order:** {learning_path}
**Suggested courses:** {courses}

Write a concise, encouraging 2-3 paragraph explanation of:
1. Why these skills are critical for the role
2. Why this particular learning sequence was chosen
3. Projected timeline and motivational advice

Tone: professional yet motivating. Avoid bullet points — use flowing prose.
""".strip()

# ── Resume parsing extraction prompt ─────────────────────────────────────────
RESUME_SKILL_EXTRACTION_PROMPT = """
Extract a structured list of technical and soft skills from the following resume text.
Return ONLY a JSON array of skill strings, nothing else.

Resume:
{resume_text}
""".strip()

# ── JD parsing prompt ────────────────────────────────────────────────────────
JD_SKILL_EXTRACTION_PROMPT = """
Extract all required and preferred skills from the following job description.
Return ONLY a JSON array of skill strings, nothing else.

Job Description:
{jd_text}
""".strip()

# ── Level classification prompt ──────────────────────────────────────────────
LEVEL_CLASSIFICATION_PROMPT = """
Based on the candidate's skill profile below, classify their overall seniority level
as one of: [Junior, Mid-Level, Senior, Principal].
Return ONLY the level label.

Skills: {skills}
""".strip()

# ── Reasoning trace prompt ────────────────────────────────────────────────────
REASONING_TRACE_PROMPT = """
Explain step-by-step your reasoning for recommending the following learning roadmap
to the candidate. Be transparent about how each skill gap was identified and why
each course was selected. Format as a numbered list.

Skill gaps: {missing_skills}
Selected courses: {courses}
""".strip()
