from app.core.settings import Settings
from app.services.orchestrator import JobApplicationOrchestrator
from app.core.logger import logger


def main():
    if not Settings.AUTO_RUN:
        logger.info("AUTO_RUN disabled. Exiting.")
        return

    orchestrator = JobApplicationOrchestrator()
    orchestrator.run()


if __name__ == "__main__":
    main()
