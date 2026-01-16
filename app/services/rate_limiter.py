import random
import time
from app.core.logger import logger
from app.core.settings import Settings


class RateLimiterService:
    def wait(self):
        delay = random.randint(
            Settings.EMAIL_DELAY_MIN,
            Settings.EMAIL_DELAY_MAX
        )
        logger.info(f"Waiting {delay} seconds before next email...")
        time.sleep(delay)
