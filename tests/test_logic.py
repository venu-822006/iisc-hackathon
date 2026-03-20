"""Logic unit tests for individual modules."""

def test_cosine_similarity():
    from backend.ai_engine.modules.similarity_matcher import cosine_similarity
    a = [1.0, 0.0]
    b = [1.0, 0.0]
    assert cosine_similarity(a, b) == pytest.approx(1.0)

def test_chunk_text():
    from backend.utils.chunking import chunk_text
    chunks = chunk_text("A" * 1000, chunk_size=100, overlap=10)
    assert len(chunks) > 1

import pytest
