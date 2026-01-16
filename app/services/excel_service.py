from pathlib import Path
from datetime import datetime
import pandas as pd
from app.core.logger import logger


class ExcelService:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.columns = ["email", "job_role", "sent_at"]

        # Create a valid Excel file if missing or empty
        if not self.file_path.exists() or self.file_path.stat().st_size == 0:
            logger.info("Initializing Excel tracking file")
            df = pd.DataFrame(columns=self.columns)
            df.to_excel(self.file_path, index=False, engine="openpyxl")

    def _read_df(self) -> pd.DataFrame:
        """
        Safely read the Excel tracking file
        """
        return pd.read_excel(self.file_path, engine="openpyxl")

    def has_email_been_sent(self, email: str) -> bool:
        """
        Check if an email already exists in tracking file
        """
        df = self._read_df()
        if df.empty:
            return False
        return email.lower() in df["email"].str.lower().values

    def record_email(self, email: str, job_role: str):
        """
        Record a successfully processed email
        """
        df = self._read_df()

        new_row = {
            "email": email,
            "job_role": job_role,
            "sent_at": datetime.now(),
        }

        if df.empty:
            df = pd.DataFrame([new_row])
        else:
            df.loc[len(df)] = new_row

        df.to_excel(self.file_path, index=False, engine="openpyxl")
        logger.info(f"Recorded email sent to: {email}")
