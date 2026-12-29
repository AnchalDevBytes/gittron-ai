import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: str
    email_verified: bool
    full_name: str | None = None
    github_username: str | None = None
    avatar_url: str | None = None
    is_active: bool
    created_at: datetime


class UserAdminResponse(UserResponse):
    """Extended view for internal admin endpoints only."""

    github_user_id: int | None = None
    is_admin: bool
    updated_at: datetime
