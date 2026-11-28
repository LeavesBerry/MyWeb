import time

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from auth import get_current_user_id
from database import get_db
from schemas import FeedBackRequest
from services.email_service import send_email
from limiter_config import limiter
from request_limit import check_user_request, update_request_record
from exceptions import APIError

router = APIRouter()

@router.post("/api/submitFeedBack")
@limiter.limit("1/1second")
async def submit_feedback(request: Request, 
        data: FeedBackRequest, 
        db: AsyncSession = Depends(get_db),
        user_id: int = Depends(get_current_user_id)):
    limit_field = "feedback"
    has_submitted, record = await check_user_request(db, user_id, limit_field)

    if has_submitted:
        raise APIError ("一天内只能提交一次反馈")

    else:
        if not update_request_record(db, user_id, record, limit_field):
                raise APIError("一天内只能提交一次反馈")
        send_email(user_email= data.user_email, text_content = data.feedback, 
                                   subject = "user_feedback")
        return JSONResponse({"msg": "提交反馈成功!"})
        
