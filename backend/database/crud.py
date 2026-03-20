"""
CRUD helpers for the onboarding engine database.
"""
from typing import Optional, List, Dict, Any


async def save_analysis(db, user_id: str, record: Dict[str, Any]) -> str:
    """Persist an analysis result and return the inserted document ID."""
    result = await db.analysis_history.insert_one({**record, "user_id": user_id})
    return str(result.inserted_id)


async def get_user_analyses(db, user_id: str) -> List[Dict[str, Any]]:
    """Fetch all analyses for a given user."""
    cursor = db.analysis_history.find({"user_id": user_id})
    return [doc async for doc in cursor]


async def get_analysis_by_id(db, analysis_id: str) -> Optional[Dict[str, Any]]:
    """Fetch a single analysis record by its ID."""
    from bson import ObjectId
    return await db.analysis_history.find_one({"_id": ObjectId(analysis_id)})
