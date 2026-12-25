import re
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

from app.core.settings import Settings
from app.core.logger import logger
from app.services.resume_service import ResumeReadError, ResumeService


class EmailService:
    def __init__(self):
        self.resume_service = ResumeService()

    def _format_job_role(self, job_role: str) -> str:
        replacements = {
            "api": "API",
            "aws": "AWS",
            "sre": "SRE",
            "devops": "DevOps",
            "qa": "QA",
            "sdet": "SDET",
            "gcp": "GCP",
            "ai": "AI",
            "ml": "ML",
            "llm": "LLM",
            "genai": "GenAI",
        }
        return re.sub(
            r"[A-Za-z]+",
            lambda match: replacements.get(
                match.group().lower(), match.group().capitalize()
            ),
            " ".join(job_role.split()),
        )

    def send_email(
        self, to_email: str, job_role: str, job_description: str = ""
    ) -> bool:
        try:
            resume = self.resume_service.load(Settings.APPLICANT_RESUME_PATH)
        except ResumeReadError as error:
            logger.error(f"Email not sent: {error}")
            return False

        skills = resume.skills_for_role(job_role, job_description)
        if not skills:
            logger.info(
                f"Skipping {job_role}: no relevant core skills found in the resume."
            )
            return False

        display_role = self._format_job_role(job_role)
        subject = f"Application for {display_role} Position"
        skills_text = skills[0] if len(skills) == 1 else (
            ", ".join(skills[:-1]) + f" and {skills[-1]}"
        )

        body = f"""
Dear Hiring Manager,

I hope this email finds you well.

My name is {Settings.APPLICANT_NAME}, and I am writing to apply for the
{display_role} position.

My relevant skills include {skills_text}.

Please find my resume attached for your review.

If you require any additional information, I would be happy to provide it.

Thank you for your time and consideration.

Kind regards,
{Settings.APPLICANT_NAME}
{Settings.APPLICANT_PHONE}
        """

        if Settings.EMAIL_DRY_RUN:
            logger.info(f"[DRY RUN] Email NOT sent to {to_email}")
            logger.info(f"[DRY RUN] Subject: {subject}")
            logger.info(f"[DRY RUN] Body:\n{body.strip()}")
            logger.info(
                f"[DRY RUN] Resume attachment: {resume.path}"
            )
            return False

        msg = MIMEMultipart()
        msg["From"] = Settings.GMAIL_USERNAME
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.attach(MIMEText(body.strip(), "plain"))

        # Attach the same PDF snapshot used to select the applicant's skills.
        attachment = MIMEApplication(resume.content, _subtype="pdf")
        attachment.add_header(
            "Content-Disposition", "attachment", filename=resume.path.name
        )
        msg.attach(attachment)
        logger.info(f"Attached resume: {resume.path.name}")

        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(
                    Settings.GMAIL_USERNAME,
                    Settings.GMAIL_APP_PASSWORD
                )
                server.send_message(msg)

            logger.info(f"Email sent successfully to {to_email}")
            return True

        except Exception as e:
            logger.error(f"Failed to send email to {to_email}: {e}")
            return False
