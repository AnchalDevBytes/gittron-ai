import asyncio
import logging
import uuid
from typing import Any

from sqlalchemy import func
from sqlalchemy.dialects.postgresql import insert

from app.database.models.plan import Plan
from app.database.session import AsyncSessionLocal, engine

logger = logging.getLogger(__name__)

PLANS: list[dict[str, Any]] = [
    {
        "code": "developer_trial",
        "name": "Developer Trial",
        "description": "Free trial with 2 total pull request reviews on 1 repository.",
        "is_active": True,
        "max_repositories": 1,
        "review_limit": 2,
        "quota_period": "lifetime",
        "max_concurrent_reviews": 1,
        "review_history_days": 14,
        "max_diff_lines": 500,
    },
    {
        "code": "recruiter_free",
        "name": "Recruiter Free",
        "description": "Manually approved access for evaluating authorized candidate repositories.",
        "is_active": True,
        "max_repositories": 1,
        "review_limit": 5,
        "quota_period": "monthly",
        "max_concurrent_reviews": 1,
        "review_history_days": 30,
        "max_diff_lines": 1000,
    },
    {
        "code": "starter",
        "name": "Starter",
        "description": "For solo developers reviewing pull requests across active projects.",
        "is_active": True,
        "max_repositories": 3,
        "review_limit": 30,
        "quota_period": "monthly",
        "max_concurrent_reviews": 1,
        "review_history_days": 30,
        "max_diff_lines": 1500,
    },
    {
        "code": "pro",
        "name": "Pro",
        "description": "Higher monthly review limits and longer history retention for power users and small teams.",
        "is_active": True,
        "max_repositories": 10,
        "review_limit": 150,
        "quota_period": "monthly",
        "max_concurrent_reviews": 1,
        "review_history_days": 90,
        "max_diff_lines": 3000,
    },
]


async def seed_plans() -> list[str]:
    rows = [{"id": uuid.uuid4(), **plan} for plan in PLANS]

    insert_stmt = insert(Plan).values(rows)
    upsert_stmt = insert_stmt.on_conflict_do_update(
        index_elements=[Plan.code],
        set_={
            "name": insert_stmt.excluded.name,
            "description": insert_stmt.excluded.description,
            "is_active": insert_stmt.excluded.is_active,
            "max_repositories": insert_stmt.excluded.max_repositories,
            "review_limit": insert_stmt.excluded.review_limit,
            "quota_period": insert_stmt.excluded.quota_period,
            "max_concurrent_reviews": insert_stmt.excluded.max_concurrent_reviews,
            "review_history_days": insert_stmt.excluded.review_history_days,
            "max_diff_lines": insert_stmt.excluded.max_diff_lines,
            # Explicitly set because on_conflict_do_update bypasses Python-side onupdate defaults.
            "updated_at": func.now(),
        },
    ).returning(Plan.code)

    async with AsyncSessionLocal() as session:
        result = await session.execute(upsert_stmt)
        synced_codes = list(result.scalars().all())
        await session.commit()

    return synced_codes


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    try:
        synced_codes = await seed_plans()
        logger.info("Seeded %d plans: %s", len(synced_codes), ", ".join(synced_codes))
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
