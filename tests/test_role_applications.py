import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.core.settings import PROFILE_ROLE_MAP, Settings
from app.services.job_parser import JobPostParserService
from app.services.orchestrator import JobApplicationOrchestrator
from app.utils.validation import match_roles, match_skills
from tests.resume_fixtures import write_resume


def job_post(title, skills="Playwright, Python, AWS", email="hiring@example.com"):
    return (
        f"Feed post\nPosition: {title}\nExperience: 2–4 years\n"
        f"Skills: {skills}\nSend your resume to {email}\n"
    )


class RoleMatchingTests(unittest.TestCase):
    def test_ai_titles_pass_parser_and_default_profile(self):
        for title in [
            "AI Engineer", "AI Developer", "AI Software Engineer",
            "Artificial Intelligence Developer", "Applied AI Engineer",
            "Generative AI Developer", "GenAI Engineer", "Gen AI Developer",
            "Agentic AI Engineer", "AI/ML Engineer", "AI ML Developer",
            "Machine Learning Engineer", "ML Developer", "LLM Engineer",
        ]:
            with self.subTest(title=title):
                with patch("app.services.job_parser.logger"):
                    posts = JobPostParserService().parse(job_post(title, "LangChain, RAG"))
                self.assertEqual(len(posts), 1)
                self.assertEqual(posts[0].matched_roles[0], title.lower())
                self.assertTrue(any(
                    keyword in posts[0].matched_roles[0]
                    for keyword in PROFILE_ROLE_MAP["python"]
                ))

    def test_ai_tools_are_recognized(self):
        for skill in [
            "PyTorch", "TensorFlow", "scikit-learn", "Hugging Face",
            "LangChain", "LangGraph", "LlamaIndex", "RAG", "LLMs",
            "Embeddings", "Prompt engineering", "Natural language processing",
        ]:
            with self.subTest(skill=skill):
                self.assertTrue(match_skills(skill))

    def test_qa_titles_pass_parser_and_default_profile(self):
        titles = [
            "QA Developer",
            "QA Automation Engineer",
            "QA Automation Tester",
            "Automation QA Engineer",
            "Quality Assurance Developer",
            "Quality Assurance (QA) Engineer",
            "Software Quality Engineer",
            "SDET",
            "Software Development Engineer in Test",
            "Software Engineer in Test",
            "Test Automation Engineer",
            "Automation Test Engineer",
            "Playwright Developer",
            "Playwright Automation Engineer",
        ]
        for title in titles:
            with self.subTest(title=title):
                with patch("app.services.job_parser.logger"):
                    posts = JobPostParserService().parse(job_post(title, "Playwright"))
                self.assertEqual(len(posts), 1)
                self.assertEqual(posts[0].matched_roles[0], title.lower())
                self.assertIn("playwright", posts[0].matched_skills)
                self.assertTrue(any(
                    keyword in posts[0].matched_roles[0]
                    for keyword in PROFILE_ROLE_MAP["python"]
                ))

    def test_advertised_title_beats_other_roles(self):
        cases = [
            (
                "Python Developer @ Previous Company\n"
                "Position: QA Developer\nWork with Python developers and cloud engineers.",
                "qa developer",
            ),
            (
                "QA Engineer @ Example\nHiring Cloud Developer\n"
                "Work with Python developers on AWS.",
                "cloud developer",
            ),
            (
                "QA automation is a useful background.\nJob Title: Python Developer\n"
                "Partner with a QA developer; use Playwright for tests.",
                "python developer",
            ),
            (
                "Python Developer @ Example\nWe're hiring!\n\n"
                "QA Automation Engineer\nPlaywright and Python.",
                "qa automation engineer",
            ),
            (
                "Python developer community\nRole:\n\nCloud Developer\nAWS",
                "cloud developer",
            ),
            (
                "#PythonDeveloper\nHiring QA Developer with Playwright",
                "qa developer",
            ),
            ("Position: 𝗤𝗔 𝗗𝗲𝘃𝗲𝗹𝗼𝗽𝗲𝗿\nPlaywright", "qa developer"),
            ("Hiring QA-Automation Engineers with Playwright", "qa automation engineer"),
            ("Hiring #QADeveloper with Playwright", "qa developer"),
            (
                "Hiring #QADeveloper; Python Developer experience is welcome.",
                "qa developer",
            ),
            (
                "Python Developer @ Previous Company\n"
                "Position: AI Engineer\nCollaborate with QA developers and cloud engineers.",
                "ai engineer",
            ),
            (
                "Position: Python Developer\nSkills: Generative AI, LangChain, AWS\n"
                "Work with AI engineers on backend services.",
                "python developer",
            ),
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(match_roles(text)[0], expected)

    def test_more_specific_role_is_preserved(self):
        for title in [
            "AWS Cloud Developer",
            "Python AWS Developer",
            "Senior Python Developer",
            "QA Automation Engineer",
            "Software Development Engineer in Test",
        ]:
            with self.subTest(title=title):
                self.assertEqual(match_roles(f"Hiring {title}")[0], title.lower())

    def test_multiple_advertised_roles_follow_post_order(self):
        self.assertEqual(
            match_roles("Open positions:\nQA Developer\nPython Developer")[0],
            "qa developer",
        )

    def test_testing_tools_are_accepted_without_python_or_aws(self):
        for skill in [
            "Playwright", "Selenium WebDriver", "Cypress", "Pytest",
            "Robot Framework", "Postman", "REST Assured", "TestNG", "JUnit",
            "Cucumber", "Behave", "JMeter", "Gatling", "k6", "API testing",
            "UI testing", "Regression testing", "End-to-end testing",
        ]:
            with self.subTest(skill=skill):
                self.assertTrue(match_skills(skill))
                with patch("app.services.job_parser.logger"):
                    self.assertEqual(
                        len(JobPostParserService().parse(job_post("QA Developer", skill))),
                        1,
                    )

    def test_cloud_providers(self):
        for title, skill in [
            ("Cloud Developer", "AWS"),
            ("Azure Cloud Developer", "Azure"),
            ("GCP Developer", "Google Cloud"),
        ]:
            with self.subTest(title=title):
                with patch("app.services.job_parser.logger"):
                    posts = JobPostParserService().parse(job_post(title, skill))
                self.assertEqual(len(posts), 1)
                self.assertEqual(posts[0].matched_roles[0], title.lower())

    def test_non_application_and_blocked_posts_remain_filtered(self):
        invalid_posts = [
            "Feed post\nI am looking for a QA developer role.\n"
            "Playwright. Send my resume to candidate@example.com",
            "Feed post\nHiring QA Developer. Vendor hotlist.\n"
            "Playwright. Send resumes to vendor@example.com",
            job_post("QA Developer", email="hiring@kpit.com"),
            job_post("QA Developer", email="noreply@example.com"),
            job_post("QA Developer").replace("2–4 years", "8–10 years"),
            "Feed post\nHiring QA Developer. Playwright. DM your resume.",
        ]
        for text in invalid_posts:
            with self.subTest(text=text):
                with patch("app.services.job_parser.logger"):
                    self.assertEqual(JobPostParserService().parse(text), [])


class EmailApplicationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        resume = Path(directory.name) / "resume.pdf"
        write_resume(resume)
        settings = patch.multiple(
            Settings,
            PROFILE="python",
            EMAIL_DRY_RUN=False,
            EMAIL_MAX_PER_SESSION=20,
            GMAIL_USERNAME="applicant@example.com",
            GMAIL_APP_PASSWORD="test-only-password",
            APPLICANT_NAME="Test Applicant",
            APPLICANT_PHONE="0000000000",
            APPLICANT_EXPERIENCE="4 years of experience",
            APPLICANT_SKILLS="Python, Playwright, AWS",
            APPLICANT_RESUME_PATH=str(resume),
        )
        settings.start()
        self.addCleanup(settings.stop)
        for module in ["email_service", "job_parser", "orchestrator"]:
            logger = patch(f"app.services.{module}.logger")
            logger.start()
            self.addCleanup(logger.stop)
        for name in ["FileReaderService", "ExcelService", "RateLimiterService"]:
            service = patch(f"app.services.orchestrator.{name}", autospec=True)
            setattr(self, name, service.start().return_value)
            self.addCleanup(service.stop)
        smtp = patch("app.services.email_service.smtplib.SMTP_SSL", autospec=True)
        self.smtp = smtp.start()
        self.addCleanup(smtp.stop)
        self.server = self.smtp.return_value.__enter__.return_value
        self.ExcelService.has_email_been_sent.return_value = False

    def test_subject_body_and_history_match_each_advertised_role(self):
        titles = [
            "QA Developer", "QA Automation Engineer", "Quality Assurance Developer",
            "Quality Assurance (QA) Engineer", "SDET", "Cloud Developer",
            "AWS Cloud Developer", "GCP Developer", "Python Developer",
            "AI Engineer", "AI Developer", "AI/ML Engineer", "GenAI Developer",
            "Machine Learning Engineer", "LLM Engineer",
        ]
        self.FileReaderService.read.return_value = "".join(
            job_post(title, email=f"hiring{index}@example.com")
            for index, title in enumerate(titles)
        )

        JobApplicationOrchestrator().run()

        self.assertEqual(self.server.send_message.call_count, len(titles))
        self.assertEqual(self.ExcelService.record_email.call_count, len(titles))
        for index, (call, title) in enumerate(zip(self.server.send_message.call_args_list, titles)):
            message = call.args[0]
            with self.subTest(title=title):
                self.assertEqual(message["Subject"], f"Application for {title} Position")
                self.assertEqual(message["To"], f"hiring{index}@example.com")
                body = message.get_payload(0).get_payload(decode=True).decode()
                self.assertIn(f"{title} position", body)
                self.assertEqual(message.get_payload(1).get_filename(), "resume.pdf")
                self.ExcelService.record_email.assert_any_call(
                    f"hiring{index}@example.com", title.lower()
                )

    def test_dry_run_previews_subject_without_sending_or_recording(self):
        self.FileReaderService.read.return_value = job_post("QA Automation Engineer")
        with patch.object(Settings, "EMAIL_DRY_RUN", True):
            with patch("app.services.email_service.logger") as logger:
                JobApplicationOrchestrator().run()
        logger.info.assert_any_call(
            "[DRY RUN] Subject: Application for QA Automation Engineer Position"
        )
        body_logs = [
            call.args[0] for call in logger.info.call_args_list
            if call.args[0].startswith("[DRY RUN] Body:")
        ]
        self.assertEqual(len(body_logs), 1)
        self.assertIn("Playwright", body_logs[0])
        self.smtp.assert_not_called()
        self.ExcelService.record_email.assert_not_called()
        self.RateLimiterService.wait.assert_not_called()

    def test_mixed_jds_get_resume_based_bodies(self):
        self.FileReaderService.read.return_value = (
            job_post("QA Developer", "API Testing, Python, Selenium", "qa@example.com")
            + job_post("Cloud Developer", "Kubernetes, Terraform", "cloud@example.com")
            + job_post("AI Engineer", "LangGraph, PyTorch", "ai@example.com")
            + job_post("Python Developer", "FastAPI, Django", "python@example.com")
        )
        with patch.object(Settings, "APPLICANT_SKILLS", "LegacySkillThatMustNotAppear"):
            with patch.object(Settings, "APPLICANT_EXPERIENCE", "Python Backend Development - 4 years"):
                JobApplicationOrchestrator().run()
        self.assertEqual(self.server.send_message.call_count, 4)
        bodies = {}
        for call in self.server.send_message.call_args_list:
            message = call.args[0]
            body = message.get_payload(0).get_payload(decode=True).decode()
            bodies[message["To"]] = body
            self.assertNotIn("LegacySkillThatMustNotAppear", body)
            self.assertNotIn("Python Backend Development", body)
        for recipient, first_skill, unsupported in [
            ("qa@example.com", "API Testing", "Selenium"),
            ("cloud@example.com", "Kubernetes", "Terraform"),
            ("ai@example.com", "LangGraph", "PyTorch"),
            ("python@example.com", "Python", "Django"),
        ]:
            with self.subTest(recipient=recipient):
                self.assertIn(f"My relevant skills include {first_skill}", bodies[recipient])
                self.assertNotIn(unsupported, bodies[recipient])
        self.assertIn("Python, FastAPI", bodies["python@example.com"])

    def test_unreadable_resume_does_not_send_or_record(self):
        self.FileReaderService.read.return_value = job_post("QA Developer")
        with patch.object(Settings, "APPLICANT_RESUME_PATH", "missing-resume.pdf"):
            JobApplicationOrchestrator().run()
        self.smtp.assert_not_called()
        self.ExcelService.record_email.assert_not_called()

    def test_resume_without_role_skills_does_not_send_or_record(self):
        write_resume(Path(Settings.APPLICANT_RESUME_PATH), "Python, FastAPI, Git")
        self.FileReaderService.read.return_value = job_post("QA Developer")
        JobApplicationOrchestrator().run()
        self.smtp.assert_not_called()
        self.ExcelService.record_email.assert_not_called()

    def test_failed_send_is_not_recorded(self):
        self.FileReaderService.read.return_value = job_post("Cloud Developer")
        self.server.send_message.side_effect = OSError("Synthetic SMTP failure")
        JobApplicationOrchestrator().run()
        self.ExcelService.record_email.assert_not_called()
        self.RateLimiterService.wait.assert_not_called()

    def test_existing_recipient_is_skipped(self):
        self.FileReaderService.read.return_value = job_post("QA Developer")
        self.ExcelService.has_email_been_sent.return_value = True
        JobApplicationOrchestrator().run()
        self.smtp.assert_not_called()

    def test_profile_restrictions(self):
        self.FileReaderService.read.return_value = (
            job_post("QA Developer", email="qa@example.com")
            + job_post("Cloud Developer", email="cloud@example.com")
            + job_post("Python Developer", email="python@example.com")
            + job_post("AI Engineer", email="ai@example.com")
        )
        for profile, role in [
            ("qa", "QA Developer"), ("cloud", "Cloud Developer"), ("ai", "AI Engineer")
        ]:
            with self.subTest(profile=profile):
                self.server.send_message.reset_mock()
                with patch.object(Settings, "PROFILE", profile):
                    JobApplicationOrchestrator().run()
                self.server.send_message.assert_called_once()
                self.assertEqual(
                    self.server.send_message.call_args.args[0]["Subject"],
                    f"Application for {role} Position",
                )


if __name__ == "__main__":
    unittest.main()
