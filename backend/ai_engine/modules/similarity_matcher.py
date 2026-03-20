"""
Similarity Matcher – cosine similarity between skill embeddings.
"""
from typing import List, Tuple
import math


def cosine_similarity(a: List[float], b: List[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x ** 2 for x in a))
    norm_b = math.sqrt(sum(x ** 2 for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def match_skills(
    query_embeddings: List[List[float]],
    catalog_embeddings: List[List[float]],
    threshold: float = 0.75,
) -> List[Tuple[int, int, float]]:
    """
    Returns (query_idx, catalog_idx, score) for pairs above threshold.
    """
    matches = []
    for i, qe in enumerate(query_embeddings):
        for j, ce in enumerate(catalog_embeddings):
            score = cosine_similarity(qe, ce)
            if score >= threshold:
                matches.append((i, j, round(score, 4)))
    return sorted(matches, key=lambda x: -x[2])
