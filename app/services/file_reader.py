from pathlib import Path
from app.core.logger import logger


class FileReaderService:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def read(self) -> str:
        if not self.file_path.exists():
            raise FileNotFoundError(f"Input file not found: {self.file_path}")

        logger.info(f"Reading job posts from: {self.file_path}")
        return self.file_path.read_text(encoding="utf-8", errors="ignore")
