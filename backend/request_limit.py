from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date
import time
from typing import Optional

from models import UserRequestLimit

request_limit_column = {
                        "change_user_email": {"type": "date", "time": 1},
                        "change_avatar": {"type": "date", "time": 1},
                        "change_bio": {"type": "date", "time": 1},
                        "change_user_name": {"type": "date", "time": 1},
                        "submit_feedback": {"type": "date", "time": 1},
                        "send_email": {"type": "tick", "time": 30}
                        }

async def check_user_request(db: AsyncSession, user_id: int, limit_field: str):
    stmt = select(UserRequestLimit).where(UserRequestLimit.user_id == user_id,
        UserRequestLimit.request_field == limit_field
    ).with_for_update()
    res = await db.execute(stmt)
    record = res.scalars().first()
    if record:
        if request_limit_column[limit_field]["type"] == "date":
            today = date.today()
            
            delta = today - record.request_date
            if delta.days >= request_limit_column[limit_field]["time"]:
                return False, record
            else:
                return True, None
        elif request_limit_column[limit_field]["type"] == "tick":
            now = int(time.time())
            delta = now- record.request_tick
            if delta >= request_limit_column[limit_field]["time"]:
                return False, record
            else:
                return True, None
    else:
        return False, None
                
    

def update_request_record(db: AsyncSession, user_id: str, record: Optional[UserRequestLimit], 
                       limit_field: str) -> bool:
    today = date.today()
    now = int(time.time())

    if not record:
        new_recode = UserRequestLimit(user_id = user_id, request_date = today, request_field = limit_field,
                                      request_tick = now)
        db.add(new_recode)
        return True
    else:
        record.request_date = today
        record.request_tick = now
        return True