from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from limiter_config import limiter

from auth import get_current_user_id
from cache import cache
from config import CACHE_TTL_SHORT, MAX_HISTORY_COUNT
from database import get_db
from models import History
from schemas import VisitListRequest

router = APIRouter()

def history_cache_key(user_id: int) -> str:
    return cache.build_key("history", user_id)


@router.post("/api/submitVisitList")
@limiter.limit("1/1minute")
async def submit_visit_list(request: Request, 
    data: VisitListRequest,
    db: AsyncSession = Depends(get_db),
    user_id: int = Depends(get_current_user_id),
):
    return JSONResponse({'msg': '业务维护中'})


@router.post("/api/getHistory")
@limiter.limit("1/1second")
async def get_history(request: Request, 
    db: AsyncSession = Depends(get_db),
    user_id: int = Depends(get_current_user_id),
):
    cache_key = history_cache_key(user_id)

    async def load_history():
        stmt = (
            select(History)
            .where(History.user_id == user_id)
            .order_by(History.creat_time.asc())
        )
        res = await db.execute(stmt)
        history = res.scalars().all()
        return [
                {
                "url": item.url,
                "title": item.title,
                "type": item.type,
                "desc": item.brief
                }
               for item in history 
            ]

    result = await cache.remember(cache_key, load_history, CACHE_TTL_SHORT)
    return JSONResponse(result)
