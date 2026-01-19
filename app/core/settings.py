import os
from dotenv import load_dotenv


# -----------------------------
# Load profile-based .env file
# -----------------------------
PROFILE = os.getenv("PROFILE", "python")
env_file = f".env.{PROFILE}"

load_dotenv(env_file)


class Settings:
    # Active profile
    PROFILE = PROFILE

    # Gmail SMTP
    GMAIL_USERNAME = os.getenv("GMAIL_USERNAME")
    GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")

    # Applicant details
    APPLICANT_NAME = os.getenv("APPLICANT_NAME")
    APPLICANT_PHONE = os.getenv("APPLICANT_PHONE")
    APPLICANT_EXPERIENCE = os.getenv("APPLICANT_EXPERIENCE")
    APPLICANT_SKILLS = os.getenv("APPLICANT_SKILLS")
    APPLICANT_RESUME_PATH = os.getenv("APPLICANT_RESUME_PATH")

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
PROFILE_ROLE_MAP = {
    "python": ["python"],
    "java": ["java"],
    "android": ["android", "mobile", "java"],
    "devops": ["devops"],
}
