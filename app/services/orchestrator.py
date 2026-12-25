from app.core.logger import logger
from app.core.settings import Settings, PROFILE_ROLE_MAP
from app.services.file_reader import FileReaderService
from app.services.job_parser import JobPostParserService
from app.services.email_service import EmailService
from app.services.excel_service import ExcelService
from app.services.rate_limiter import RateLimiterService


class JobApplicationOrchestrator:
    def __init__(self):
        self.file_reader = FileReaderService("data/hr_emails.txt")
        self.parser = JobPostParserService()
        self.email_service = EmailService()
        self.excel_service = ExcelService("data/email_tracking.xlsx")
        self.rate_limiter = RateLimiterService()

    def run(self):
        logger.info("Starting Job Application Automation")

        content = self.file_reader.read()
        job_posts = self.parser.parse(content)

        processed_count = 0
        allowed_keywords = PROFILE_ROLE_MAP.get(Settings.PROFILE, [])

        for post in job_posts:
            # -----------------------------------
            # PROFILE-BASED ROLE FILTERING
            # -----------------------------------
            selected_role = None
            for role in post.matched_roles:
                if any(keyword in role.lower() for keyword in allowed_keywords):
                    selected_role = role
                    break

            if not selected_role:
                logger.info(
                    f"Skipping job not matching profile '{Settings.PROFILE}': {post.matched_roles}"
                )
                continue

            logger.info(f"Matched job role: {selected_role}")

            for email in post.emails:
                if processed_count >= Settings.EMAIL_MAX_PER_SESSION:
                    logger.info("Max email limit reached for this session")
                    return

                if self.excel_service.has_email_been_sent(email, selected_role):
                    logger.info(
                        f"Skipping recipient already contacted for {selected_role}: {email}"
                    )
                    continue

                email_sent = self.email_service.send_email(
                    email, selected_role, post.raw_text
                )
                if email_sent:
                    self.excel_service.record_email(email, selected_role)
                    self.rate_limiter.wait()

                processed_count += 1

        logger.info("Job Application Automation finished")
