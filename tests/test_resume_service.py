import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pypdf import PdfReader

from app.services.resume_service import ResumeReadError, ResumeService, role_family
from tests.resume_fixtures import write_resume


class ResumeServiceTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "resume.pdf"
        write_resume(self.path)
        self.service = ResumeService()

    def test_reads_actual_pdf_and_keeps_attachment_snapshot(self):
        profile = self.service.load(str(self.path))
        self.assertIn("Playwright", profile.skills)
        self.assertIn("LangChain", profile.skills)
        self.assertNotIn("Selenium", profile.skills)
        self.assertEqual(profile.content, self.path.read_bytes())

    def test_each_role_highlights_its_own_skills(self):
        profile = self.service.load(str(self.path))
        for role, first_skill, excluded in [
            ("QA Developer", "Playwright", "FastAPI"),
            ("Cloud Developer", "AWS", "Playwright"),
            ("AI Engineer", "Generative AI", "Playwright"),
            ("Python Developer", "Python", "LangChain"),
        ]:
            with self.subTest(role=role):
                skills = profile.skills_for_role(role)
                self.assertEqual(skills[0], first_skill)
                self.assertNotIn(excluded, skills)
                self.assertLessEqual(len(skills), 8)

    def test_jd_prioritizes_existing_skills_without_adding_claims(self):
        profile = self.service.load(str(self.path))
        skills = profile.skills_for_role(
            "QA Engineer", "Required: Python, API Testing, Selenium, Cypress"
        )
        self.assertEqual(skills[0], "API Testing")
        self.assertLess(skills.index("Playwright"), skills.index("Python"))
        self.assertNotIn("Selenium", skills)
        self.assertNotIn("Cypress", skills)

    def test_caches_same_resume_and_reloads_changes(self):
        with patch("app.services.resume_service.PdfReader", wraps=PdfReader) as reader:
            first = self.service.load(str(self.path))
            self.assertIs(first, self.service.load(str(self.path)))
            reader.assert_called_once()
            write_resume(self.path, "Testing: Selenium and API Testing")
            updated = self.service.load(str(self.path))
        self.assertIn("Selenium", updated.skills)
        self.assertNotIn("Playwright", updated.skills)

    def test_skill_aliases_and_word_boundaries(self):
        write_resume(
            self.path,
            "Skills: py test, Amazon Web Services, ci/ cd, GenAI, REST API, postgres\n"
            "Not skills: playwrighting, ragtime",
        )
        profile = self.service.load(str(self.path))
        self.assertTrue(
            {"Pytest", "AWS", "CI/CD", "Generative AI", "REST APIs", "PostgreSQL"}
            <= profile.skills
        )
        self.assertNotIn("Playwright", profile.skills)
        self.assertNotIn("RAG", profile.skills)

    def test_supporting_language_alone_does_not_claim_qa_or_ai_experience(self):
        write_resume(self.path, "Skills: Python, FastAPI, Git")
        profile = self.service.load(str(self.path))
        self.assertEqual(profile.skills_for_role("QA Engineer", "Playwright, Python"), [])
        self.assertEqual(profile.skills_for_role("AI Engineer", "LangChain, Python"), [])
        self.assertEqual(profile.skills_for_role("Python Developer")[0], "Python")

    def test_unreadable_or_empty_resume_has_clear_error(self):
        for path in [None, str(self.path.with_name("missing.pdf"))]:
            with self.subTest(path=path), self.assertRaises(ResumeReadError):
                self.service.load(path)
        write_resume(self.path, "")
        with self.assertRaisesRegex(ResumeReadError, "no extractable text"):
            self.service.load(str(self.path))
        self.path.write_bytes(b"%PDF-1.4\nCorrupt resume\n%%EOF")
        with self.assertRaises(ResumeReadError):
            self.service.load(str(self.path))

    def test_role_families_cover_title_variants(self):
        for role, family in [
            ("SDET", "qa"), ("Automation Tester", "qa"),
            ("Software Engineer in Test", "qa"), ("Playwright Developer", "qa"),
            ("DevOps Engineer", "cloud"), ("Site Reliability Engineer", "cloud"),
            ("AWS Cloud Developer", "cloud"), ("AI/ML Engineer", "ai"),
            ("LLM Engineer", "ai"), ("GenAI Developer", "ai"),
            ("Machine Learning Engineer", "ai"), ("Backend Engineer", "python"),
        ]:
            with self.subTest(role=role):
                self.assertEqual(role_family(role), family)


if __name__ == "__main__":
    unittest.main()
