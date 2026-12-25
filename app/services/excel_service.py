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

    def has_email_been_sent(self, email: str, job_role: str | None = None) -> bool:
        """
        Check whether this recipient was already contacted for this role.

        With no role, preserve the old behavior and check the recipient alone.
        """
        df = self._read_df()
        if df.empty:
            return False

        recipient_matches = df["email"].fillna("").str.lower().eq(email.lower())
        if job_role is None:
            return bool(recipient_matches.any())

        role_matches = (
            df["job_role"].fillna("").str.casefold().eq(job_role.casefold())
        )
        return bool((recipient_matches & role_matches).any())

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
