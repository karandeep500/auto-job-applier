import re

# -----------------------
# CONSTANTS
# -----------------------

EMAIL_REGEX = re.compile(
    r"([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)"
)

VALID_ROLES = [
   # Python
    "python developer",
    "python backend developer",
    "python full stack developer",
    "AWS cloud developer",
    "python engineer",

    # Java / Android
    "java developer",
    "java backend developer",
    "java full stack developer",
    "backend developer",
    "spring boot developer",
    
    # Android
    "android developer",
    "android engineer",
    "kotlin developer",
    "AOSP Developer",
    "mobile application developer",
    "android app developer",

    # DevOps
    "devops",
    "AWS cloud",
    "devops engineer",
    "site reliability engineer",
    "sre engineer",
    "dev ops"
]

REQUIRED_SKILLS = [
    "java",
    "spring boot",
    "microservices",
    "react",
    "aws",
    
    "mysql",
    "fast api",
    "postgress",
    "kotlin",
    "postgresql",
    "android",
    "python",
    "go"
]


# -----------------------
# VALIDATORS
# -----------------------

def extract_emails(text: str) -> list[str]:
    return list(set(EMAIL_REGEX.findall(text.lower())))


def has_valid_experience(text: str) -> bool:
    """
    Accepts: 0-5 years experience
    """
    matches = re.findall(r"(\d+)\s*\+?\s*years?", text.lower())
    for m in matches:
        if 0 <= int(m) <= 5:
            return True
    return False


def match_roles(text: str) -> list[str]:
    text = text.lower()
    return [role for role in VALID_ROLES if role in text]


def match_skills(text: str) -> list[str]:
    text = text.lower()
    return [skill for skill in REQUIRED_SKILLS if skill in text]
