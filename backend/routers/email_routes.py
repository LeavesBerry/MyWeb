from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from limiter_config import limiter
from datetime import date

from cache import cache
from config import CACHE_TTL_LONG, CACHE_TTL_MEDIUM
from database import get_db
from exceptions import APIError
from models import Email, UserBase, UserProfile
from schemas import EmailGetRequest, EmailSendRequest
from auth import get_current_user_id
from request_limit import check_user_request, update_request_record

router = APIRouter()

def email_detail_cache_key(user_id: int, email_index: int) -> str:
    return 

@router.get("/api/getAllEmailInfo")
@limiter.limit("1/1second")
async def get_all_email_info(request: Request, db: AsyncSession = Depends(get_db), 
                             user_id: int = Depends(get_current_user_id)):
    cache_key = cache.build_key("email", "list", user_id)

    async def load_email_info():
        stmt = select(Email.title, Email.type, Email.email_index, Email.email_date,
                          Email.brief).where(Email.user_id == user_id)
        res = await db.execute(stmt)
        emails = res.all()
        return [
            {
                "title": item.title,
                "type": item.type,
                "desc": item.brief,
                "id": item.email_index,
                "email_date": item.email_date.isoformat(),
            }
            for item in emails
        ]

    result = await cache.remember(cache_key, load_email_info, CACHE_TTL_MEDIUM)
    return JSONResponse(result)


@router.post("/api/getEmailContent")
@limiter.limit("1/1second")
async def get_email_content(request: Request, data: EmailGetRequest, 
                        db: AsyncSession = Depends(get_db), user_id = Depends(get_current_user_id)):
    cache_key = cache.build_key("email", "detail", user_id, data.id)

    async def load_email():
        stmt = select(Email.user_id ,Email.email_index, Email.title, Email.main_md, 
                      Email.brief).where(Email.email_index == data.id, Email.user_id == user_id)
        res = await db.execute(stmt)
        item = res.first()
        if not item:
            raise APIError("邮件不存在")
        return {"main_md": item.main_md, "title": item.title, "desc": item.brief}

    result = await cache.remember(cache_key, load_email, CACHE_TTL_LONG)
    return JSONResponse(result)

@router.post("/api/sendEmail")
@limiter.limit("1/5seconds")
async def send_email(request: Request, data: EmailSendRequest,
                     db: AsyncSession = Depends(get_db), user_id = Depends(get_current_user_id)):
    limit_field = "send_email"
    has_sent, record = await check_user_request(db, user_id, limit_field)

    if has_sent:
        raise APIError("邮件发送过于频繁")

    if len(data.email_text) > 1000:
        data.email_text = data.email_text[0:1001]

    if len(data.email_title) > 100:
        data.email_title = data.email_title[0:101]

    recipient_email = data.recipient_email
    recipient_id = data.recipient_id

    if recipient_email and recipient_id is None:
        stmt = select(UserBase.user_email, UserBase.user_id).where(UserBase.user_email == data.recipient_email)
        res = await db.execute(stmt)
        recipient = res.filter
        recipient_id = recipient.user_id

    stmt = select(UserProfile).where(UserProfile.user_id == recipient_id)
    res = await db.execute(stmt)
    recipient_info = res.scalars().first()

    if recipient_info is None:
        raise APIError("未找到对应用户")
    
    if not update_request_record(db, user_id, record, limit_field):
        raise APIError("邮件发送过于频繁")

    new_email = Email(user_id = recipient_id, email_index = recipient_info.last_email_index + 1, 
                      title = data.email_title, main_md = data.email_text, 
                      type = "user" if str(user_id) not in recipient_info.black_list else "blacker", 
                      brief = f'一封来自ID为{user_id}的用户的邮件',
                      email_date = date.today())

    recipient_info.last_email_index += 1

    db.add(new_email)
    await db.commit()
    cache.delete(cache.build_key("email", "list", recipient_id))

    return JSONResponse({"msg": f'成功给{recipient_id}号用户发送邮件'})