import math

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from limiter_config import limiter

from cache import cache
from config import CACHE_TTL_LONG, CACHE_TTL_MEDIUM
from database import get_db
from exceptions import APIError
from models import Essay, EssayTag, Tag
from schemas import EssayRequest

router = APIRouter()

LOT_SIZE = 20

@router.post("/api/getMaxPage")
@limiter.limit("1/1second")
async def get_max_page(request: Request, data: EssayRequest, db: AsyncSession = Depends(get_db)):
    cache_key = cache.build_key("max_page", f'{data.essay_type}', f'{data.essay_tag}', "int")

    async def load_max_page():
        stmt = select(func.count(Essay.id)).where(
            Essay.is_public == 1,
            Essay.essay_type == data.essay_type
        )
        if data.essay_tag != 'all':
            stmt = (
                stmt
                .join(EssayTag, Essay.id == EssayTag.essay_id)
                .join(Tag, Tag.id == EssayTag.tag_id)
                .where(Tag.name == data.essay_tag)
                .distinct()
            )

        res = await db.execute(stmt)
        total = math.ceil(res.scalar_one() / 10)
        return total
        

    result = await cache.remember(cache_key, load_max_page, CACHE_TTL_MEDIUM)
    return JSONResponse({"max_page": result})

@router.post('/api/getEssayInfo')
@limiter.limit("1/1second")
async def get_essay_info(request: Request, data: EssayRequest, db: AsyncSession = Depends(get_db)):
    cache_key = cache.build_key(
        "essay_info", f'{data.essay_lot}', f'{data.essay_type}', f'{data.essay_tag}', "list"
        )

    async def load_essay_info():
        stmt = select(
            Essay.id, Essay.title, Essay.brief, Essay.essay_date
        ).where(
            Essay.is_public == 1,
            Essay.essay_type == data.essay_type
        )
        if data.essay_tag != 'all':
            stmt = (
                stmt
                .join(EssayTag, Essay.id == EssayTag.essay_id)
                .join(Tag, Tag.id == EssayTag.tag_id)
                .where(Tag.name == data.essay_tag)
                .distinct()
            )

        stmt = stmt.order_by(Essay.essay_date.desc(), Essay.id.desc())

        offset_num = data.essay_lot * LOT_SIZE
        stmt = stmt.offset(offset_num).limit(LOT_SIZE)
        res = await db.execute(stmt)

        essay = res.all()

        return [
            {
                "title": item.title,
                'id': item.id,
                "desc": item.brief,
                "essay_date": item.essay_date.isoformat()
            }
            for item in essay
        ]

    result = await cache.remember(cache_key, load_essay_info, CACHE_TTL_MEDIUM)
    return JSONResponse(result)