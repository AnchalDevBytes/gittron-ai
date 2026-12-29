import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict

from app.schemas.plan import EntitlementResponse

WorkspaceType = Literal["personal", "recruiter", "team"]
WorkspaceRole = Literal["owner", "admin", "member"]


class WorkspaceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    slug: str
    workspace_type: WorkspaceType
    owner_id: uuid.UUID
    created_at: datetime
    updated_at: datetime


class WorkspaceMemberResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    workspace_id: uuid.UUID
    user_id: uuid.UUID
    role: WorkspaceRole
    created_at: datetime


class WorkspaceDetailResponse(WorkspaceResponse):
    entitlement: EntitlementResponse | None = None
