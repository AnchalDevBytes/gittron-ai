import re
import uuid
from datetime import datetime
from typing import Literal
from urllib.parse import urlparse

from pydantic import BaseModel, ConfigDict, Field, field_validator

RecruiterApplicationStatus = Literal["pending", "approved", "rejected"]
_EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class RecruiterApplicationCreate(BaseModel):
    # Here we are using 'str_strip_whitespace=True' to automatically strip whitespace from string fields because it handling incoming JSON body not outgoing DB rows.
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    company_name: str = Field(..., min_length=2, max_length=200)
    work_email: str = Field(..., min_length=5, max_length=320)
    linkedin_url: str = Field(..., min_length=12, max_length=500)

    @field_validator("work_email")
    @classmethod
    def validate_work_email(cls, value: str) -> str:
        normalized = value.lower()
        if not _EMAIL_PATTERN.match(normalized):
            raise ValueError("Enter a valid email address.")
        return normalized

    @field_validator("linkedin_url")
    @classmethod
    def validate_linkedin_url(cls, value: str) -> str:
        parsed = urlparse(value)
        host = parsed.hostname or ""
        is_linkedin_host = host == "linkedin.com" or host.endswith(".linkedin.com")
        if parsed.scheme != "https" or not is_linkedin_host or parsed.path in ("", "/"):
            raise ValueError("Enter a valid https:// LinkedIn profile or company URL.")
        return value


class RecruiterApplicationResponse(BaseModel):
    """Applicant-facing view; intentionally excludes admin notes and reviewer ID."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    company_name: str
    work_email: str
    linkedin_url: str
    status: RecruiterApplicationStatus
    reviewed_at: datetime | None = None
    created_at: datetime
    updated_at: datetime
