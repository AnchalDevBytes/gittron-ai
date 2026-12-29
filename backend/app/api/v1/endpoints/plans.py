from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.plan import Plan
from app.database.session import get_db
from app.schemas.plan import PlanResponse

router = APIRouter(tags=["plans"])


@router.get(
    "/plans",
    response_model=list[PlanResponse],
    status_code=status.HTTP_200_OK,
)
async def list_plans(
    db: AsyncSession = Depends(get_db),
) -> list[Plan]:
    stmt = (
        select(Plan)
        .where(Plan.is_active.is_(True))
        .order_by(Plan.max_repositories, Plan.review_limit)
    )
    result = await db.execute(stmt)
    return list(result.scalars().all())
