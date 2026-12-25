from pathlib import Path

from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject


RESUME_TEXT = """Software Engineer with 4 years of experience
Testing: Playwright, Pytest, API Testing, Test Automation, Unit Testing,
Integration Testing, Postman
Cloud: AWS, Docker, Kubernetes, CI/CD, GitHub Actions, Linux, Grafana
AI: Generative AI, LLM Applications, RAG, Agentic AI, LangChain, LangGraph,
Prompt Engineering, Function Calling, Embeddings
Backend: Python, FastAPI, Flask, REST APIs, PostgreSQL, MySQL, SQL, Microservices
Other: OAuth2, JWT, Git, Jira, JavaScript, TypeScript
"""


def write_resume(path: Path, text: str = RESUME_TEXT) -> None:
    """Create a text-based PDF fixture without relying on a private resume."""
    writer = PdfWriter()
    page = writer.add_blank_page(width=612, height=792)
    page[NameObject("/Resources")] = DictionaryObject({
        NameObject("/Font"): DictionaryObject({
            NameObject("/F1"): DictionaryObject({
                NameObject("/Type"): NameObject("/Font"),
                NameObject("/Subtype"): NameObject("/Type1"),
                NameObject("/BaseFont"): NameObject("/Helvetica"),
            }),
        }),
    })
    commands = ["BT /F1 10 Tf 40 740 Td 14 TL"]
    for line in text.splitlines():
        escaped = line.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        commands.append(f"({escaped}) Tj T*")
    commands.append("ET")
    stream = DecodedStreamObject()
    stream.set_data("\n".join(commands).encode("ascii"))
    page[NameObject("/Contents")] = writer._add_object(stream)
    writer.write(path)
