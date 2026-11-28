import json

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from limiter_config import limiter

from cache import cache
from config import CACHE_TTL_LONG, CACHE_TTL_MEDIUM
from database import get_db
from exceptions import APIError
from models import Anno
from schemas import AnnoRequest

router = APIRouter()

@router.get("/api/getAllAnnoInfo")
@limiter.limit("1/1second")
async def get_all_anno_info(request: Request, db: AsyncSession = Depends(get_db)):
    cache_key = cache.build_key("anno", "list")

    async def load_anno_info():
        stmt = select(Anno.title, Anno.type, Anno.id, Anno.anno_date, Anno.brief)
        res = await db.execute(stmt)
        annos = res.all()
        return [
            {
                "title": item.title,
                "type": item.type,
                "desc": item.brief,
                "id": item.id,
                "anno_date": item.anno_date.isoformat(),
            }
            for item in annos
        ]

    result = await cache.remember(cache_key, load_anno_info, CACHE_TTL_MEDIUM)
    return JSONResponse(result)


@router.post("/api/getAnnounceContent")
@limiter.limit("1/1second")
async def get_anno_content(request: Request, data: AnnoRequest, db: AsyncSession = Depends(get_db)):
    cache_key = cache.build_key("anno", "detail", data.id)

    async def load_anno():
        stmt = select(Anno.id, Anno.title, Anno.main_md, Anno.brief).where(Anno.id == data.id)
        res = await db.execute(stmt)
        item = res.first()
        if not item:
            raise APIError("公告不存在")
        return {"main_md": item.main_md, "title": item.title, "desc": item.brief}

    result = await cache.remember(cache_key, load_anno, CACHE_TTL_LONG)
    return JSONResponse(result)
