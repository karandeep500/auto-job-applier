from pydantic import BaseModel
from typing import List


class JobPost(BaseModel):
    raw_text: str
    emails: List[str]
    experience_required: str | None = None
    matched_roles: List[str] = []
    matched_skills: List[str] = []
