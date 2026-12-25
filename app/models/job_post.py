from pydantic import BaseModel, Field
from typing import List


class JobPost(BaseModel):
    raw_text: str
    emails: List[str]
    experience_required: str | None = None
    matched_roles: List[str] = Field(default_factory=list)
    matched_skills: List[str] = Field(default_factory=list)
