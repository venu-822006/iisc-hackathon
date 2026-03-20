"""
Build the vector DB from the course catalog.
Run: python scripts/build_vector_db.py
"""
import json
from backend.ai_engine.modules.embedding_engine import embed_texts
from backend.vector_store.vector_manager import build_faiss_index

CATALOG_PATH = "backend/knowledge_base/course_catalog.json"
INDEX_PATH   = "backend/vector_store/faiss_index/courses.index"

def main():
    with open(CATALOG_PATH) as f:
        catalog = json.load(f)

    texts = [f"{c['title']} {' '.join(c['skills_covered'])}" for c in catalog]
    embeddings = embed_texts(texts)
    build_faiss_index(embeddings, INDEX_PATH)
    print(f"Built FAISS index with {len(texts)} courses → {INDEX_PATH}")

if __name__ == "__main__":
    main()
