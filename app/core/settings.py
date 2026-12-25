import os
from pathlib import Path
from dotenv import load_dotenv


# -----------------------------
# Load .env file (single or profile-based)
# -----------------------------
workspace_root = Path(__file__).parent.parent.parent

# Try to load single .env file first, fall back to profile-based
if (workspace_root / ".env").exists():
    load_dotenv(workspace_root / ".env")
else:
    PROFILE = os.getenv("PROFILE", "python")
    env_file = f".env.{PROFILE}"
    load_dotenv(workspace_root / env_file)

PROFILE = os.getenv("PROFILE", "python")


class Settings:
    # Active profile
    PROFILE = PROFILE

    # Gmail SMTP
    GMAIL_USERNAME = os.getenv("GMAIL_USERNAME")
    GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")

    # Applicant details
    APPLICANT_NAME = os.getenv("APPLICANT_NAME")
    APPLICANT_PHONE = os.getenv("APPLICANT_PHONE")
    APPLICANT_RESUME_PATH = os.getenv("APPLICANT_RESUME_PATH")

    # Legacy values; outgoing email skills now come from the attached resume.
    APPLICANT_EXPERIENCE = os.getenv("APPLICANT_EXPERIENCE")
    APPLICANT_SKILLS = os.getenv("APPLICANT_SKILLS")

    # Email behavior
    EMAIL_MAX_PER_SESSION = int(os.getenv("EMAIL_MAX_PER_SESSION", 40))
    EMAIL_DELAY_MIN = int(os.getenv("EMAIL_DELAY_MIN", 30))
    EMAIL_DELAY_MAX = int(os.getenv("EMAIL_DELAY_MAX", 60))
    EMAIL_DRY_RUN = os.getenv("EMAIL_DRY_RUN", "true").lower() == "true"

    # App behavior
    AUTO_RUN = os.getenv("AUTO_RUN", "true").lower() == "true"
    



# ------------------------------------
# Profile → Allowed role keyword mapping
# ------------------------------------
QA_ROLE_KEYWORDS = [
    "qa",
    "quality assurance",
    "quality engineer",
    "test",
    "sdet",
    "playwright",
    "selenium",
]

CLOUD_ROLE_KEYWORDS = ["aws", "cloud", "azure", "gcp"]
AI_ROLE_KEYWORDS = ["ai", "artificial intelligence", "machine learning", "ml", "llm"]

PROFILE_ROLE_MAP = {
    "python": [
        "python",
        "backend",
        "api",
        *CLOUD_ROLE_KEYWORDS,
        *QA_ROLE_KEYWORDS,
        *AI_ROLE_KEYWORDS,
        "platform",
        "devops",
        "dev ops",
        "site reliability",
        "sre",
        "production",
        "infrastructure",
    ],
    "qa": QA_ROLE_KEYWORDS,
    "cloud": CLOUD_ROLE_KEYWORDS,
    "ai": AI_ROLE_KEYWORDS,
}
