import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, Integer, String, Text, true
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin

class Plan(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "plans"

    code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        index=True,
        nullable=False
    )
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default=true()
    )

    # Quota defaults
    max_repositories: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    review_limit: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    quota_period: Mapped[str] = mapped_column(
        Enum(
            "lifetime",
            "monthly",
            name="quota_period",
            native_enum=False,
            create_constraint=True
        ),
        nullable=False,
    )    
    max_concurrent_reviews: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1
    )
    review_history_days: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=30
    )
    max_diff_lines: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1000
    )


class Entitlement(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Active limits assigned to a workspace.

    Limits are snapshotted from Plan so editing a plan later does not silently alter existing users, and individual recruiter/beta workspace can be overriden.
    """

    __tablename__ = "entitlements"

    workspace_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("workspaces.id", ondelete="CASCADE"),
        unique=True,
        index=True,
        nullable=False,
    )
    plan_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("plans.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    max_repositories: Mapped[int] = mapped_column(
        Integer, 
        nullable=False
    )
    review_limit: Mapped[int] = mapped_column(
        Integer, 
        nullable=False
    )
    quota_period: Mapped[str] = mapped_column(
        Enum(
            "lifetime",
            "monthly",
            name="entitlement_quota_period",
            native_enum=False,
            create_constraint=True,
        ),
        nullable=False,
    )
    max_concurrent_reviews: Mapped[int] = mapped_column(
        Integer, 
        nullable=False, 
        default=1
    )
    review_history_days: Mapped[int] = mapped_column(
        Integer, 
        nullable=False, 
        default=30
    )
    max_diff_lines: Mapped[int] = mapped_column(
        Integer, 
        nullable=False, 
        default=1000
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, 
        nullable=False, 
        default=True, 
        server_default=true()
    )
    expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), 
        nullable=True
    )

    workspace = relationship("Workspace", back_populates="entitlement")
    plan = relationship("Plan")

    