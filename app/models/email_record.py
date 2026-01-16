from pydantic import BaseModel
from datetime import datetime


class EmailRecord(BaseModel):
    email: str
    job_role: str
    sent_at: datetime
