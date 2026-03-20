"""
Embedding Engine – wraps sentence-transformers for text vectorization.
"""
from typing import List


def embed_texts(texts: List[str]) -> List[List[float]]:
    """
    Convert a list of text strings into embedding vectors.
    Uses 'all-MiniLM-L6-v2' by default (see core/constants.py).
    """
    try:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer("all-MiniLM-L6-v2")
        embeddings = model.encode(texts, convert_to_numpy=True)
        return embeddings.tolist()
    except ImportError:
        # Fallback: return zero vectors
        return [[0.0] * 384 for _ in texts]
