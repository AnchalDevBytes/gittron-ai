import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict

QuotaPeriod = Literal["lifetime", "monthly"]


class PlanResponse(BaseModel):
    # SQLAlchemy queries return SQLAlchemy ORM model objects (Plan(...)) where values stored as attributes(plan.id, plan.code) rather than dict keys(plan["id"]). So Pydantic needs to be told to use from_attributes=True to map attributes to model fields instead of expecting a dict.
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    code: str
    name: str
    description: str | None = None
    is_active: bool
    max_repositories: int
    review_limit: int
    quota_period: QuotaPeriod
    max_concurrent_reviews: int
    review_history_days: int
    max_diff_lines: int
    created_at: datetime
    updated_at: datetime


class EntitlementResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    workspace_id: uuid.UUID
    plan_id: uuid.UUID
    max_repositories: int
    review_limit: int
    quota_period: QuotaPeriod
    max_concurrent_reviews: int
    review_history_days: int
    max_diff_lines: int
    is_active: bool
    expires_at: datetime | None = None
    plan: PlanResponse | None = None
