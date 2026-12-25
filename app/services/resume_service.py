from dataclasses import dataclass
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import PdfReadError

from app.core.settings import AI_ROLE_KEYWORDS, CLOUD_ROLE_KEYWORDS, QA_ROLE_KEYWORDS
from app.utils.validation import _contains_term


# These are candidate skills, not claims about the applicant. Only skills
# actually found in the attached resume can be included in an email.
ROLE_CORE_SKILLS = {
    "qa": (
        "Playwright", "Pytest", "Test Automation", "API Testing", "Unit Testing",
        "Integration Testing", "Postman", "Selenium", "Cypress", "Robot Framework",
        "REST Assured", "TestNG", "JUnit", "Cucumber", "Behave", "BDD",
        "JMeter", "Gatling", "k6", "Regression Testing", "UI Testing",
    ),
    "cloud": (
        "AWS", "Docker", "Kubernetes", "CI/CD", "GitHub Actions", "Linux",
        "Grafana", "Production Support", "Azure", "GCP", "Terraform", "Jenkins",
        "CloudWatch", "Lambda", "ECS", "S3", "Prometheus",
    ),
    "ai": (
        "Generative AI", "LLMs", "RAG", "Agentic AI", "LangChain", "LangGraph",
        "Prompt Engineering", "Function Calling", "Embeddings", "Machine Learning",
        "Deep Learning", "PyTorch", "TensorFlow", "scikit-learn", "Hugging Face",
        "LlamaIndex", "NLP", "Vector Databases",
    ),
    "python": (
        "Python", "FastAPI", "Flask", "REST APIs", "PostgreSQL", "MySQL", "SQL",
        "Microservices", "API Integration", "Async Processing", "OAuth2", "JWT",
        "Django", "SQL Query Optimization",
    ),
}

ROLE_SUPPORTING_SKILLS = {
    "qa": ("Python", "JavaScript", "TypeScript", "SQL", "CI/CD", "GitHub Actions", "Git", "Jira"),
    "cloud": ("Python", "REST APIs", "Microservices", "PostgreSQL", "SQL", "Git"),
    "ai": ("Python", "FastAPI", "Flask", "REST APIs", "PostgreSQL", "Docker", "Git"),
    "python": ("Docker", "AWS", "CI/CD", "Git", "Pytest", "Playwright", "Linux"),
}

SKILL_ALIASES = {
    "Pytest": ("py test",),
    "Test Automation": ("automated testing", "automation testing", "automated tests"),
    "Unit Testing": ("unit tests",),
    "Integration Testing": ("integration tests",),
    "REST APIs": ("rest api",),
    "PostgreSQL": ("postgres",),
    "CI/CD": ("ci cd",),
    "AWS": ("amazon web services",),
    "GCP": ("google cloud",),
    "Kubernetes": ("k8s",),
    "Generative AI": ("genai", "gen ai"),
    "LLMs": ("llm", "large language models", "large language model"),
    "RAG": ("retrieval augmented generation",),
    "Agentic AI": ("ai agents",),
    "Machine Learning": ("ml",),
    "scikit-learn": ("scikit learn", "sklearn"),
    "Hugging Face": ("huggingface",),
    "NLP": ("natural language processing",),
    "Vector Databases": ("vector database",),
    "OAuth2": ("oauth 2", "oauth 2.0"),
    "JWT": ("json web tokens",),
}


class ResumeReadError(ValueError):
    """The configured resume cannot supply readable text for personalization."""


def _has_skill(text: str, skill: str) -> bool:
    return any(
        _contains_term(text, alias)
        for alias in (skill, *SKILL_ALIASES.get(skill, ()))
    )


def role_family(job_role: str) -> str:
    role = job_role.lower()
    if any(keyword in role for keyword in QA_ROLE_KEYWORDS):
        return "qa"
    if any(keyword in role for keyword in AI_ROLE_KEYWORDS):
        return "ai"
    cloud_keywords = [
        *CLOUD_ROLE_KEYWORDS, "devops", "dev ops", "platform", "site reliability",
        "sre", "infrastructure", "production",
    ]
    if any(keyword in role for keyword in cloud_keywords):
        return "cloud"
    return "python"


@dataclass(frozen=True)
class ResumeProfile:
    path: Path
    content: bytes
    skills: frozenset[str]

    def skills_for_role(self, job_role: str, job_description: str = "") -> list[str]:
        family = role_family(job_role)
        core = [skill for skill in ROLE_CORE_SKILLS[family] if skill in self.skills]
        if not core:
            return []
        supporting = [
            skill for skill in ROLE_SUPPORTING_SKILLS[family] if skill in self.skills
        ]
        # Keep the role's core skills ahead of supporting languages/tools, then
        # prioritize JD matches within each group. The JD never supplies claims.
        core.sort(key=lambda skill: not _has_skill(job_description, skill))
        supporting.sort(key=lambda skill: not _has_skill(job_description, skill))
        return (core + supporting)[:8]


class ResumeService:
    def __init__(self):
        self._cache_key: tuple[Path, int, int] | None = None
        self._profile: ResumeProfile | None = None

    def load(self, resume_path: str | None) -> ResumeProfile:
        if not resume_path:
            raise ResumeReadError("APPLICANT_RESUME_PATH is not configured.")

        try:
            path = Path(resume_path).resolve()
            stat = path.stat()
            cache_key = (path, stat.st_mtime_ns, stat.st_size)
            if cache_key == self._cache_key and self._profile is not None:
                return self._profile

            content = path.read_bytes()
            reader = PdfReader(BytesIO(content))
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
        except (OSError, PdfReadError, ValueError) as error:
            raise ResumeReadError(f"Unable to read resume '{resume_path}': {error}") from error

        if not text.strip():
            raise ResumeReadError(
                "The resume has no extractable text. Use a text-based PDF."
            )

        known_skills = {
            skill
            for groups in (ROLE_CORE_SKILLS, ROLE_SUPPORTING_SKILLS)
            for skills in groups.values()
            for skill in skills
        }
        profile = ResumeProfile(
            path=path,
            content=content,
            skills=frozenset(skill for skill in known_skills if _has_skill(text, skill)),
        )
        self._cache_key = cache_key
        self._profile = profile
        return profile
