import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

from app.core.settings import Settings
from app.core.logger import logger


class EmailService:
    def send_email(self, to_email: str, job_role: str):
        subject = f"Application for {job_role}"

        body = f"""
Dear Hiring Manager,

I hope this email finds you well.

My name is {Settings.APPLICANT_NAME}, and I am writing to apply for the
{job_role} position. I have {Settings.APPLICANT_EXPERIENCE} and hands-on
experience working with {Settings.APPLICANT_SKILLS}.

Please find my resume attached for your review.

If you require any additional information, I would be happy to provide it.

Thank you for your time and consideration.

Kind regards,
{Settings.APPLICANT_NAME}
{Settings.APPLICANT_PHONE}
        """

        if Settings.EMAIL_DRY_RUN:
            logger.info(f"[DRY RUN] Email NOT sent to {to_email}")
            logger.info(
                f"[DRY RUN] Resume attachment: {Settings.APPLICANT_RESUME_PATH}"
            )
            return

        msg = MIMEMultipart()
        msg["From"] = Settings.GMAIL_USERNAME
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.attach(MIMEText(body.strip(), "plain"))

        # Attach resume
        resume_path = Settings.APPLICANT_RESUME_PATH

        if resume_path and os.path.exists(resume_path):
            with open(resume_path, "rb") as f:
                attachment = MIMEApplication(f.read(), _subtype="pdf")
                attachment.add_header(
                    "Content-Disposition",
                    "attachment",
                    filename=os.path.basename(resume_path),
                )
                msg.attach(attachment)

            logger.info(f"Attached resume: {os.path.basename(resume_path)}")
        else:
            logger.error("Resume file not found. Email not sent.")
            return

        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(
                    Settings.GMAIL_USERNAME,
                    Settings.GMAIL_APP_PASSWORD
                )
                server.send_message(msg)

            logger.info(f"Email sent successfully to {to_email}")

        except Exception as e:
            logger.error(f"Failed to send email to {to_email}: {e}")
