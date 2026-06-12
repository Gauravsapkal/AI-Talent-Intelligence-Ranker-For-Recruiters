"""
config.py

Redrob AI Talent Intelligence Ranker

Central configuration file.
"""

import os

# =====================================================
# PROJECT PATHS
# =====================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "output"
)

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)

# =====================================================
# DATA FILES
# =====================================================

CANDIDATES_FILE = os.path.join(
    DATA_DIR,
    "candidates.jsonl"
)

JOB_DESCRIPTION_FILE = os.path.join(
    DATA_DIR,
    "job_description.md"
)

SCHEMA_FILE = os.path.join(
    DATA_DIR,
    "candidate_schema.json"
)

# =====================================================
# OUTPUT
# =====================================================

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "team_submission.csv"
)

# =====================================================
# MODEL
# =====================================================

EMBEDDING_MODEL = (
    "sentence-transformers/all-MiniLM-L6-v2"
)

# =====================================================
# CHALLENGE SETTINGS
# =====================================================

TOP_K = 100

RANDOM_SEED = 42

# =====================================================
# FINAL SCORING WEIGHTS
# =====================================================

SEMANTIC_WEIGHT = 0.25

SKILL_WEIGHT = 0.20

CAREER_WEIGHT = 0.15

BEHAVIOR_WEIGHT = 0.15

PRODUCT_WEIGHT = 0.10

TRUST_WEIGHT = 0.15

# =====================================================
# CORE AI SKILLS
# =====================================================

CORE_AI_SKILLS = [

    "retrieval",
    "hybrid retrieval",
    "semantic search",

    "ranking",
    "reranking",
    "re-ranking",
    "learning to rank",

    "embeddings",
    "sentence transformers",
    "bge",
    "e5",

    "llm",
    "large language models",

    "lora",
    "qlora",
    "peft",
    "fine tuning",
    "fine-tuning",

    "pinecone",
    "weaviate",
    "qdrant",
    "milvus",
    "faiss",
    "elasticsearch",
    "opensearch",

    "machine learning",
    "deep learning",
    "nlp",

    "ndcg",
    "mrr",
    "map",
    "evaluation",

    "python"
]

# =====================================================
# TARGET ROLES
# =====================================================

TARGET_TITLES = [

    "ai engineer",

    "machine learning engineer",

    "ml engineer",

    "applied scientist",

    "research engineer",

    "nlp engineer",

    "search engineer",

    "ranking engineer",

    "recommendation engineer",

    "data scientist",

    "software engineer",

    "backend engineer",

    "data engineer"
]

# =====================================================
# NEGATIVE ROLES
# =====================================================

NEGATIVE_TITLES = [

    "marketing manager",

    "operations manager",

    "sales manager",

    "hr manager",

    "recruiter",

    "talent acquisition",

    "accountant",

    "customer support",

    "business analyst",

    "content writer",

    "seo specialist"
]

# =====================================================
# PRODUCT SIGNALS
# =====================================================

PRODUCT_KEYWORDS = [

    "production",

    "deployment",

    "deployed",

    "shipped",

    "released",

    "launched",

    "users",

    "customers",

    "customer feedback",

    "real-time",

    "latency",

    "throughput",

    "scale",

    "distributed",

    "optimization",

    "evaluation",

    "a/b testing",

    "ab testing",

    "online experimentation",

    "benchmark",

    "product",

    "feature ownership",

    "ownership",

    "go live",

    "rollout"
]

# =====================================================
# STARTUP SIGNALS
# =====================================================

STARTUP_KEYWORDS = [

    "startup",

    "early stage",

    "founding engineer",

    "seed",

    "series a",

    "series b",

    "greenfield",

    "0 to 1",

    "ownership",

    "cross functional"
]

# =====================================================
# RESEARCH SIGNALS
# =====================================================

RESEARCH_KEYWORDS = [

    "research",

    "research assistant",

    "research fellow",

    "academic",

    "publication",

    "paper",

    "thesis",

    "journal",

    "conference",

    "laboratory",

    "phd"
]

# =====================================================
# LLM / GENAI SIGNALS
# =====================================================

LANGCHAIN_KEYWORDS = [

    "langchain",

    "chatgpt",

    "prompt engineering",

    "openai api",

    "llm",

    "rag",

    "agentic ai",

    "generative ai"
]

# =====================================================
# PRODUCTION ENGINEERING
# =====================================================

PRODUCTION_KEYWORDS = [

    "production",

    "deployment",

    "users",

    "latency",

    "scale",

    "monitoring",

    "pipeline",

    "real-time",

    "distributed",

    "online system"
]

# =====================================================
# PREFERRED LOCATIONS
# =====================================================

PREFERRED_LOCATIONS = [

    "pune",

    "bangalore",

    "bengaluru",

    "hyderabad",

    "mumbai",

    "delhi",

    "gurgaon",

    "gurugram",

    "noida"
]

# =====================================================
# BEHAVIOR THRESHOLDS
# =====================================================

GOOD_RESPONSE_RATE = 0.50

GOOD_INTERVIEW_RATE = 0.70

GOOD_GITHUB_SCORE = 40

GOOD_PROFILE_COMPLETENESS = 80

# =====================================================
# TRUST THRESHOLDS
# =====================================================

GOOD_ASSESSMENT_SCORE = 70

GOOD_RECRUITER_SAVES = 10

GOOD_SEARCH_APPEARANCE = 100

# =====================================================
# RISK PENALTIES
# =====================================================

NO_GITHUB_PENALTY = 10

INACTIVE_USER_PENALTY = 15

LONG_NOTICE_PERIOD_PENALTY = 10

MANAGER_ONLY_PENALTY = 15

RESEARCH_ONLY_PENALTY = 20

LANGCHAIN_ONLY_PENALTY = 15

LOW_RESPONSE_PENALTY = 10

# =====================================================
# BATCH PROCESSING
# =====================================================

EMBEDDING_BATCH_SIZE = 128

MAX_WORKERS = 4

# =====================================================
# SUBMISSION
# =====================================================

SUBMISSION_COLUMNS = [

    "candidate_id",

    "rank",

    "score",

    "reasoning"
]