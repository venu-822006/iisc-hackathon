# ── Application-wide constants ────────────────────────────────────────────────

APP_NAME = "AI Adaptive Onboarding Engine"
APP_VERSION = "1.0.0"

# Supported file types for resume upload
SUPPORTED_RESUME_FORMATS = [".pdf", ".docx", ".txt"]

# Skill matching thresholds
SKILL_MATCH_THRESHOLD = 0.75          # cosine-similarity cutoff
MAX_COURSES_RECOMMENDED = 10

# Embedding model
DEFAULT_EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# LLM
DEFAULT_LLM_MODEL = "mistralai/mistral-7b-instruct"
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

# Vector store
FAISS_INDEX_PATH = "backend/vector_store/faiss_index"
CHROMA_DB_PATH   = "backend/vector_store/chroma_db"

# JWT
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24   # 1 day
ALGORITHM = "HS256"
