import time

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from exceptions import APIError
from models import Code


async def check_code_rate(user_email: str, db: AsyncSession):
    now = time.time()
    stmt = select(Code).where(Code.user_email == user_email)
    res = await db.execute(stmt)
    last = res.scalars().first()
    if last and now - last.create_time < 60:
        raise APIError("验证码发送过于频繁")


async def clean_expired_codes(db: AsyncSession):
    now = time.time()
    stmt = delete(Code).where(now - Code.create_time > 300)
    await db.execute(stmt)
    await db.commit()
