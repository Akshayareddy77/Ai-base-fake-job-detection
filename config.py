"""
Global configuration for Fake Job Detection Platform
"""
import os

# ─────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "database", "fake_jobs.db")
MODELS_DIR = os.path.join(BASE_DIR, "models")
DATASETS_DIR = os.path.join(BASE_DIR, "datasets")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")

# Create directories if they don't exist
for d in [MODELS_DIR, DATASETS_DIR, UPLOADS_DIR, os.path.join(BASE_DIR, "database")]:
    os.makedirs(d, exist_ok=True)

# ─────────────────────────────────────────────
# App Settings
# ─────────────────────────────────────────────
APP_TITLE = "JobGuard AI"
APP_SUBTITLE = "Fake Job Detection & Career Safety Platform"
APP_VERSION = "1.0.0"

# ─────────────────────────────────────────────
# Model Paths
# ─────────────────────────────────────────────
MODEL_LR_PATH = os.path.join(MODELS_DIR, "model_lr.pkl")
MODEL_RF_PATH = os.path.join(MODELS_DIR, "model_rf.pkl")
VECTORIZER_PATH = os.path.join(MODELS_DIR, "vectorizer.pkl")

# ─────────────────────────────────────────────
# Admin Credentials (default, stored in DB)
# ─────────────────────────────────────────────
DEFAULT_ADMIN_EMAIL = "admin@jobguard.ai"
DEFAULT_ADMIN_PASSWORD = "Admin@123"

# ─────────────────────────────────────────────
# Scam Keywords
# ─────────────────────────────────────────────
SCAM_KEYWORDS = [
    "registration fee", "processing fee", "training fee",
    "security deposit", "easy money", "instant joining",
    "earn daily", "guaranteed income", "no experience needed",
    "work from home unlimited", "part time earn lakhs",
    "no interview", "immediate joining", "100% placement",
    "mlm", "multi level marketing", "downline", "referral bonus",
    "whatsapp group", "online typing job", "data entry earn",
    "ad posting", "click ads", "survey jobs earn",
    "money back guarantee", "send money", "pay first",
    "investment required", "buy kit", "purchase starter kit"
]

PAYMENT_PATTERNS = [
    r'₹\s*[\d,]+',
    r'rs\.?\s*[\d,]+',
    r'inr\s*[\d,]+',
    r'\$\s*[\d,]+',
    r'[\d,]+\s*(?:rupees?|rs|inr)',
]

# ─────────────────────────────────────────────
# Risk Thresholds
# ─────────────────────────────────────────────
RISK_LEVELS = {
    "Low": (0, 35),
    "Medium": (35, 65),
    "High": (65, 100),
}

# ─────────────────────────────────────────────
# Job Types & Categories
# ─────────────────────────────────────────────
JOB_TYPES = ["Full-time", "Part-time", "Remote", "Contract", "Internship", "Freelance"]
JOB_CATEGORIES = [
    "Software Development", "Data Science", "Marketing", "Sales",
    "Finance", "HR", "Design", "Customer Support", "Operations",
    "Healthcare", "Education", "Engineering", "Legal", "Others"
]
EXPERIENCE_LEVELS = ["Fresher", "0-1 years", "1-3 years", "3-5 years", "5+ years", "10+ years"]

# ─────────────────────────────────────────────
# Safety Score Weights
# ─────────────────────────────────────────────
SAFETY_WEIGHTS = {
    "ml_prediction": 0.35,
    "scam_keywords": 0.25,
    "payment_request": 0.20,
    "company_profile": 0.10,
    "salary_range": 0.10,
}
