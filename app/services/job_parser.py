from app.models.job_post import JobPost
from app.utils.validation import (
    extract_recipient_emails,
    has_valid_experience,
    match_roles,
    match_skills,
)
from app.core.logger import logger


class JobPostParserService:
    FEED_SPLITTER = "Feed post"

    def parse(self, raw_content: str) -> list[JobPost]:
        posts = raw_content.split(self.FEED_SPLITTER)
        logger.info(f"Total feed posts found: {len(posts)}")

        valid_posts: list[JobPost] = []

        for post in posts:
            post = post.strip()
            if not post:
                continue

            # 1. Only accept recruiter/job-opening posts with application emails.
            emails = extract_recipient_emails(post)
            if not emails:
                continue

            # 2. Experience validation
            if not has_valid_experience(post):
                continue

            # 3. Role matching
            roles = match_roles(post)
            if not roles:
                continue

            # 4. Skill matching
            skills = match_skills(post)
            if not skills:
                continue

            job_post = JobPost(
                raw_text=post,
                emails=emails,
                matched_roles=roles,
                matched_skills=skills,
            )

            valid_posts.append(job_post)

        logger.info(f"Valid job posts after filtering: {len(valid_posts)}")
        return valid_posts
