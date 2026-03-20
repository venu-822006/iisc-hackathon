"""Tests for FastAPI endpoints."""
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_analyze_endpoint_missing_fields():
    """Should return 422 when required fields are absent."""
    from backend.api.main import app
    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.post("/api/analyze/")
    assert resp.status_code == 422
