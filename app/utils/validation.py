import re
import unicodedata

# -----------------------
# CONSTANTS
# -----------------------

EMAIL_REGEX = re.compile(
    r"([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)"
)

EXPERIENCE_MIN_YEARS = 0
EXPERIENCE_MAX_YEARS = 4

VALID_ROLES = [
    # Python / backend
    "python developer",
    "python backend developer",
    "python full stack developer",
    "python engineer",
    "senior python developer",
    "lead python developer",
    "backend developer",
    "backend engineer",
    "api developer",
    "software engineer",
    "software developer",
    
    # AWS / cloud
    "python aws developer",
    "aws python developer",
    "aws developer",
    "cloud developer",
    "aws cloud developer",
    "aws cloud engineer",
    "aws engineer",
    "cloud engineer",
    "cloud architect",
    "cloud application developer",
    "cloud software engineer",
    "azure developer",
    "azure cloud developer",
    "azure engineer",
    "gcp developer",
    "gcp cloud developer",
    "gcp engineer",

    # AI / machine learning
    "ai engineer",
    "ai developer",
    "ai software engineer",
    "ai software developer",
    "artificial intelligence engineer",
    "artificial intelligence developer",
    "applied ai engineer",
    "generative ai engineer",
    "generative ai developer",
    "genai engineer",
    "genai developer",
    "gen ai engineer",
    "gen ai developer",
    "agentic ai engineer",
    "agentic ai developer",
    "ai/ml engineer",
    "ai/ml developer",
    "ai ml engineer",
    "ai ml developer",
    "machine learning engineer",
    "machine learning developer",
    "ml engineer",
    "ml developer",
    "llm engineer",
    "llm developer",

    # QA / test automation
    "qa developer",
    "qa engineer",
    "qa tester",
    "qa analyst",
    "qa lead",
    "qa automation developer",
    "qa automation engineer",
    "qa automation tester",
    "qa automation",
    "automation qa engineer",
    "quality assurance developer",
    "quality assurance engineer",
    "quality assurance (qa) engineer",
    "quality assurance analyst",
    "quality assurance tester",
    "quality assurance automation engineer",
    "quality engineer",
    "software quality engineer",
    "software quality assurance engineer",
    "test automation developer",
    "test automation engineer",
    "automation test engineer",
    "automation testing engineer",
    "automation tester",
    "test engineer",
    "software tester",
    "sdet",
    "software development engineer in test",
    "software developer in test",
    "software engineer in test",
    "playwright developer",
    "playwright engineer",
    "playwright automation engineer",
    "playwright tester",
    "selenium automation engineer",

    # Platform / reliability
    "platform engineer",
    "platform developer",
    "devops engineer",
    "devops",
    "dev ops",
    "site reliability engineer",
    "sre engineer",
    "sre",
    "production engineer",
    "infrastructure engineer",
]

REQUIRED_SKILLS = [
    "python",
    "fast api",
    "fastapi",
    "django",
    "flask",
    "boto3",
    "postgresql",
    "postgress",
    "mysql",
    "mongodb",
    "sql",
    "playwright",
    "selenium",
    "selenium webdriver",
    "cypress",
    "pytest",
    "robot framework",
    "postman",
    "rest assured",
    "testng",
    "junit",
    "cucumber",
    "behave",
    "bdd",
    "jmeter",
    "gatling",
    "k6",
    "test automation",
    "automation testing",
    "automated testing",
    "api testing",
    "ui testing",
    "database testing",
    "regression testing",
    "end to end testing",
    "e2e testing",
    "ai",
    "artificial intelligence",
    "machine learning",
    "ml",
    "deep learning",
    "generative ai",
    "genai",
    "gen ai",
    "agentic ai",
    "llm",
    "rag",
    "retrieval augmented generation",
    "langchain",
    "langgraph",
    "llamaindex",
    "pytorch",
    "tensorflow",
    "scikit learn",
    "hugging face",
    "transformers",
    "vector database",
    "embeddings",
    "prompt engineering",
    "nlp",
    "natural language processing",
    "aws",
    "amazon web services",
    "azure",
    "gcp",
    "google cloud",
    "lambda",
    "ecs",
    "dynamodb",
    "s3",
    "cloudwatch",
    "docker",
    "kubernetes",
    "terraform",
    "ci/cd",
    "github actions",
    "jenkins",
    "microservices",
    "rest api",
    "rest apis",
    "platform",
    "devops",
    "dev ops",
    "site reliability",
    "sre",
    "observability",
    "prometheus",
    "grafana",
    "linux",
]

NON_APPLICATION_PATTERNS = [
    # Vendor / candidate marketing posts. These ask recruiters for requirements
    # and are the main source of "we are not recruiters" replies.
    re.compile(r"\bbench\s*sales\b"),
    re.compile(r"\bbenchsales\b"),
    re.compile(r"\bhot\s*list\b"),
    re.compile(r"\bhotlist\b"),
    re.compile(r"\bvendors?\s+list\b"),
    re.compile(r"\bmy updated hotlist\b"),
    re.compile(r"\badd my email id\b"),
    re.compile(r"\bget requirements\b"),
    re.compile(r"\bshare your requirements\b"),
    re.compile(r"\bonly for us it recruiters\b"),
    re.compile(r"\bavailable consultants\b"),
    re.compile(r"\bconsultants available\b"),
    re.compile(r"\btop best candidates\b"),
    re.compile(r"\bmarketing my candidates\b"),
    re.compile(r"\bcandidates? searching\b"),

    # Candidate / learner posts, not recruiter application targets.
    re.compile(r"\bopen to opportunities\b"),
    re.compile(r"\bactively looking for (?:a |new )?(?:job|role|opportunit)"),
    re.compile(r"\bcurrently looking for (?:a |new )?(?:job|role|opportunit)"),
    re.compile(r"\bi (?:am|'m) looking for (?:a |new )?(?:job|role|opportunit)"),
    re.compile(r"\bi (?:am|'m) seeking (?:a |new )?(?:job|role|opportunit)"),
    re.compile(r"\blooking for (?:on-site|hybrid|remote).{0,80}\broles?\b"),
    re.compile(r"\bview job preferences\b"),
    re.compile(r"\baspiring\b.{0,80}\b(developer|engineer|analyst)"),
    re.compile(r"\bstudent at\b"),
    re.compile(r"\bday\s+\d+\b.{0,80}\b(learning|python|coding)"),
    re.compile(r"\btoday, i (?:learned|explored|applied)\b"),
    re.compile(r"\b100days?ofcode\b"),

    # Similar keywords but different job family.
    re.compile(r"\btrainer hiring\b"),
    re.compile(r"\bpython trainer\b"),
    re.compile(r"\btechnical trainer\b"),
    re.compile(r"\bcorporate trainer\b"),
    re.compile(r"\bcollege training\b"),
    re.compile(r"\binstructor\b"),
]

JOB_INTENT_PATTERNS = [
    re.compile(r"\bwe(?:'re| are) hiring\b"),
    re.compile(r"\bwe(?:'re| are) looking for\b"),
    re.compile(r"\bhiring\b"),
    re.compile(r"\bhiring alert\b"),
    re.compile(r"\bjob opening\b"),
    re.compile(r"\bopen positions?\b"),
    re.compile(r"\bvacanc(?:y|ies)\b"),
    re.compile(r"\brole\s*[:|-]"),
    re.compile(r"\bposition\s*[:|-]"),
    re.compile(r"\b(?:job\s+)?title\s*[:|-]"),
    re.compile(r"\bseeking (?:an?|experienced|skilled|talented|motivated)?\b"),
    re.compile(r"\bjoin our (?:team|client)\b"),
    re.compile(r"\bclient is looking\b"),
]

APPLICATION_CONTACT_PATTERNS = [
    re.compile(
        r"\b(interested candidates?|applicants?|suitable candidates?)\b"
        r".{0,140}\b(send|share|email|mail|apply|reach|connect|submit)\b"
    ),
    re.compile(r"\b(send|share|forward|email|mail|submit)\b.{0,100}\b(resumes?|cvs?|profiles?|applications?)\b"),
    re.compile(r"\b(resumes?|cvs?|profiles?|applications?)\b.{0,100}\b(to|at|on|via)\b"),
    re.compile(r"\bapply\s+(now|by|at|to|here|directly)\b"),
    re.compile(r"\breach (?:me|out)\b.{0,80}\b(at|on|for|directly)\b"),
]

EMAIL_CONTEXT_PATTERNS = [
    re.compile(r"\b(send|share|email|mail|apply|resume|cv|profile|hiring|recruiter|hr|talent)\b"),
]

EXPERIENCE_REGEX = re.compile(
    r"(?P<start>\d+)\s*"
    r"(?:(?:\+)|(?:-|to)\s*(?P<end>\d+))?\s*"
    r"(?:years?|yrs?|yoe)\b"
)

EXPERIENCE_CONTEXT_WORDS = (
    "experience",
    "exp",
    "yoe",
    "hands-on",
    "professional",
    "minimum",
    "min",
    "overall",
    "relevant",
    "required",
)

BLOCKED_EMAIL_PREFIXES = (
    "no-reply",
    "noreply",
    "do-not-reply",
    "donotreply",
)

BLOCKED_RECIPIENT_EMAILS = {
    "sreekutty.km@neurealm.com",
}

BLOCKED_RECIPIENT_DOMAINS = {
    # Do not apply to current / previous companies.
    "neurealm.com",
    "kpit.com",
    "metronlabs.com",
}


# -----------------------
# VALIDATORS
# -----------------------

def _normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).lower()
    text = text.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", text).strip()


def _matches_any(text: str, patterns: list[re.Pattern]) -> bool:
    return any(pattern.search(text) for pattern in patterns)


def _term_pattern(term: str) -> re.Pattern:
    term = _normalize_text(term)
    words = term.split()
    separator = r"[\s_/#-]*"
    suffix = r"s?" if not term.endswith("s") else ""

    if len(words) > 1:
        body = separator.join(re.escape(word) for word in words)
    else:
        body = re.escape(term)

    return re.compile(rf"(?<![a-z0-9]){body}{suffix}(?![a-z0-9])")


def _contains_term(text: str, term: str) -> bool:
    return _term_pattern(term).search(_normalize_text(text)) is not None


def _is_blocked_email(email: str) -> bool:
    email = email.lower()
    local_part, _, domain = email.partition("@")

    if email in BLOCKED_RECIPIENT_EMAILS:
        return True

    if local_part.startswith(BLOCKED_EMAIL_PREFIXES):
        return True

    return any(
        domain == blocked_domain or domain.endswith(f".{blocked_domain}")
        for blocked_domain in BLOCKED_RECIPIENT_DOMAINS
    )


def extract_emails(text: str) -> list[str]:
    emails: list[str] = []

    for raw_email in EMAIL_REGEX.findall(text):
        email = raw_email.lower().strip(".,;:)]}>")
        if _is_blocked_email(email) or email in emails:
            continue
        emails.append(email)

    return emails


def is_job_application_post(text: str) -> bool:
    normalized = _normalize_text(text)

    if _matches_any(normalized, NON_APPLICATION_PATTERNS):
        return False

    if not _matches_any(normalized, JOB_INTENT_PATTERNS):
        return False

    if _matches_any(normalized, APPLICATION_CONTACT_PATTERNS):
        return True

    for email_match in EMAIL_REGEX.finditer(normalized):
        start = max(0, email_match.start() - 180)
        end = min(len(normalized), email_match.end() + 180)
        if _matches_any(normalized[start:end], EMAIL_CONTEXT_PATTERNS):
            return True

    return False


def extract_recipient_emails(text: str) -> list[str]:
    if not is_job_application_post(text):
        return []

    return extract_emails(text)


def has_valid_experience(text: str) -> bool:
    """
    Accepts postings in the configured experience range.
    Posts without an explicit experience requirement are allowed.
    """
    normalized = _normalize_text(text)
    experience_ranges: list[tuple[int, int]] = []

    for match in EXPERIENCE_REGEX.finditer(normalized):
        start = max(0, match.start() - 45)
        end = min(len(normalized), match.end() + 45)
        context = normalized[start:end]

        if not any(word in context for word in EXPERIENCE_CONTEXT_WORDS):
            continue

        range_start = int(match.group("start"))
        range_end = int(match.group("end") or range_start)
        experience_ranges.append((range_start, range_end))

    if not experience_ranges:
        return True

    for range_start, range_end in experience_ranges:
        if (
            range_end >= EXPERIENCE_MIN_YEARS
            and range_start <= EXPERIENCE_MAX_YEARS
        ):
            return True

    return False


ROLE_HEADING_PATTERN = re.compile(
    r"\b(?:(?:job\s+)?title|roles?|positions?)\s*[:|=-]"
)
ROLE_HIRING_PATTERN = re.compile(
    r"\b(?:hiring|looking for|seeking|recruiting|openings? for)\b"
)


def match_roles(text: str) -> list[str]:
    """Rank advertised titles before incidental roles and preserve specificity.

    The orchestrator uses the first profile-compatible result for the email
    subject. A QA title should win over a Python developer mentioned in the
    requirements, and AWS Cloud Developer should win over Cloud Developer.
    """
    matches: dict[str, tuple[int, int, int, int]] = {}
    patterns = [(role, _term_pattern(role)) for role in VALID_ROLES]
    previous_line = ""

    for line_number, raw_line in enumerate(text.splitlines()):
        line = _normalize_text(raw_line)
        if not line:
            continue
        for role, pattern in patterns:
            for match in pattern.finditer(line):
                prefix = line[:match.start()]
                starts_title = not re.search(r"[a-z0-9]", prefix)
                if ROLE_HEADING_PATTERN.search(prefix) or (
                    starts_title and ROLE_HEADING_PATTERN.search(previous_line)
                ):
                    priority = 0
                elif ROLE_HIRING_PATTERN.search(prefix) or (
                    starts_title and ROLE_HIRING_PATTERN.search(previous_line)
                ):
                    priority = 1
                elif prefix.endswith("#"):
                    priority = 4
                elif starts_title and match.end() == len(line):
                    priority = 2
                else:
                    priority = 3

                rank = (priority, line_number, match.start(), -len(match.group()))
                if role not in matches or rank < matches[role]:
                    matches[role] = rank
        previous_line = line

    return sorted(matches, key=matches.get)


def match_skills(text: str) -> list[str]:
    return [skill for skill in REQUIRED_SKILLS if _contains_term(text, skill)]
