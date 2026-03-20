"""
Vector Store Manager
====================
Manages FAISS and ChromaDB indices for course/skill embeddings.
"""
from typing import List

# ── FAISS helpers ─────────────────────────────────────────────────────────────

def build_faiss_index(embeddings: List[List[float]], save_path: str):
    """Build and persist a FAISS index from embedding vectors."""
    try:
        import faiss, numpy as np
        dim = len(embeddings[0])
        index = faiss.IndexFlatL2(dim)
        index.add(np.array(embeddings, dtype="float32"))
        faiss.write_index(index, save_path)
    except ImportError:
        print("faiss-cpu not installed — skipping index build.")


def search_faiss(query_embedding: List[float], index_path: str, k: int = 5):
    """Search a persisted FAISS index and return top-k indices."""
    try:
        import faiss, numpy as np
        index = faiss.read_index(index_path)
        query = np.array([query_embedding], dtype="float32")
        distances, indices = index.search(query, k)
        return indices[0].tolist()
    except ImportError:
        return []


# ── ChromaDB helpers ──────────────────────────────────────────────────────────

def get_chroma_collection(collection_name: str, persist_dir: str):
    """Return (or create) a ChromaDB collection."""
    try:
        import chromadb
        client = chromadb.PersistentClient(path=persist_dir)
        return client.get_or_create_collection(collection_name)
    except ImportError:
        print("chromadb not installed — skipping.")
        return None
