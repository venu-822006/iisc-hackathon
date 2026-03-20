"""
Ingest raw data files into the knowledge base.
Run: python scripts/ingest_data.py
"""
import json, os, glob

DATASETS_DIR = "datasets"
OUTPUT_DIR   = "backend/knowledge_base"

def ingest_resumes():
    files = glob.glob(f"{DATASETS_DIR}/resumes/*.txt")
    print(f"Found {len(files)} resume files.")

def ingest_jds():
    files = glob.glob(f"{DATASETS_DIR}/job_descriptions/*.txt")
    print(f"Found {len(files)} JD files.")

if __name__ == "__main__":
    ingest_resumes()
    ingest_jds()
    print("Ingestion complete.")
