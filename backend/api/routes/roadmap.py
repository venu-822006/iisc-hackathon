"""
API Route: /api/roadmap
Returns a saved or freshly-generated learning roadmap for a user.
"""
from fastapi import APIRouter, HTTPException
from typing import Optional

router = APIRouter(prefix="/api/roadmap", tags=["roadmap"])


@router.get("/{user_id}")
async def get_roadmap(user_id: str, job_title: Optional[str] = None):
    """
    Retrieve the latest roadmap for a given user.
    Optionally filter by target job title.
    """
    # TODO: query DB for saved roadmap
    return {
        "user_id": user_id,
        "job_title": job_title or "General",
        "roadmap": [],
        "message": "Roadmap retrieval not yet implemented — connect to database/crud.py."
    }
