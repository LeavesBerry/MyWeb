from __future__ import annotations
import time
from typing import List, Optional

from sqlalchemy import (
    Integer, String, Text, Float, ForeignKey, JSON, Date,
    UniqueConstraint, Index, func, BigInteger
)
from sqlalchemy.orm import relationship, mapped_column, Mapped
from database import Base


class UserBase(Base):
    __tablename__ = "user_base"

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    user_email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False, index=True)
    user_name: Mapped[str] = mapped_column(String(80), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(256), nullable=False)

    # 反向关联
    profile: Mapped[Optional["UserProfile"]] = relationship(back_populates="user")
    request_limits: Mapped[List["UserRequestLimit"]] = relationship(back_populates="user")
    colls: Mapped[List["Coll"]] = relationship(back_populates="user")
    histories: Mapped[List["History"]] = relationship(back_populates="user")
    emails: Mapped[List["Email"]] = relationship(back_populates="user")


class UserProfile(Base):
    __tablename__ = "user_profile"

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("user_base.user_id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
        unique=True,
        index=True,
    )
    avatar_url: Mapped[str] = mapped_column(
        String(100),
        default="/static/avatar/default_avatar_1.jpg"
    )
    bio: Mapped[str] = mapped_column(String(30), default="你好,世界")
    level_xp: Mapped[int] = mapped_column(Integer, default=1000, nullable=False)
    last_email_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    black_list: Mapped[list] = mapped_column(JSON, nullable=True, default=[])

    user: Mapped["UserBase"] = relationship(back_populates="profile")


class UserRequestLimit(Base):
    __tablename__ = "user_request_limit"

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("user_base.user_id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
        index=True,
    )
    request_date: Mapped[Date] = mapped_column(Date, nullable=False, primary_key=True)
    request_field: Mapped[str] = mapped_column(String(30), nullable=False, primary_key=True)
    request_tick: Mapped[int] = mapped_column(Integer, default=1, nullable=False)

    user: Mapped["UserBase"] = relationship(back_populates="request_limits")


class Code(Base):
    __tablename__ = "code"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    user_email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False, index=True)
    code: Mapped[str] = mapped_column(String(10), nullable=False)
    create_time: Mapped[int] = mapped_column(Integer, default=lambda: int(time.time()))


class LimLogin(Base):
    __tablename__ = "lim_login"

    user_ip: Mapped[str] = mapped_column(String(100), primary_key=True, unique=True, index=True, nullable=False)
    try_times: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    lim_start_time: Mapped[float] = mapped_column(Float, default=0, nullable=False)
    lim_time: Mapped[int] = mapped_column(Integer, default=0, nullable=False)


class Coll(Base):
    __tablename__ = "coll"

    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user_base.user_id"), primary_key=True, nullable=False, index=True)
    url: Mapped[str] = mapped_column(String(200), nullable=False, primary_key=True)
    url_hash: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    title: Mapped[Optional[str]] = mapped_column(String(255), default="未知界面")
    type: Mapped[Optional[str]] = mapped_column(String(10), default="other")
    brief: Mapped[Optional[str]] = mapped_column(String(25), default="未在本站详细注册的界面")

    user: Mapped["UserBase"] = relationship(back_populates="colls")


class History(Base):
    __tablename__ = "history"

    id: Mapped[int] = mapped_column(Integer, nullable=False, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user_base.user_id"), nullable=False, index=True)
    url: Mapped[str] = mapped_column(String(200), nullable=False)
    title: Mapped[str] = mapped_column(String(255), default="未知界面", nullable=False)
    type: Mapped[str] = mapped_column(String(10), default="other", nullable=False)
    brief: Mapped[str] = mapped_column(String(25), default="未在本站详细注册的界面", nullable=False)
    creat_time: Mapped[int] = mapped_column(Integer, default=lambda: int(time.time()), index=True)

    user: Mapped["UserBase"] = relationship(back_populates="histories")


class Anno(Base):
    __tablename__ = "anno"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    title: Mapped[str] = mapped_column(String(255), default="公告", nullable=False)
    type: Mapped[str] = mapped_column(String(10), default="other", nullable=False)
    brief: Mapped[str] = mapped_column(String(25), default="未在本站详细注册的界面", nullable=False)
    main_md: Mapped[str] = mapped_column(Text(), nullable=False)
    anno_date: Mapped[Date] = mapped_column(Date, nullable=False)


class Email(Base):
    __tablename__ = "email"

    id: Mapped[int] = mapped_column(Integer, nullable=False, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user_base.user_id"), nullable=False, index=True)
    email_index: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(255), default="邮件", nullable=False)
    type: Mapped[str] = mapped_column(String(10), default="other", nullable=False)
    brief: Mapped[str] = mapped_column(String(25), default="未在本站详细注册的界面", nullable=False)
    main_md: Mapped[str] = mapped_column(Text(), nullable=False)
    email_date: Mapped[Date] = mapped_column(Date, nullable=False)

    user: Mapped["UserBase"] = relationship(back_populates="emails")


class Pages(Base):
    __tablename__ = "pages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    url: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    title: Mapped[str] = mapped_column(String(255), default="未知界面", nullable=False)
    type: Mapped[str] = mapped_column(String(10), default="other", nullable=False)
    brief: Mapped[str] = mapped_column(String(25), default="未在本站详细注册的界面", nullable=False)


class TextRes(Base):
    __tablename__ = "text_res"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    text: Mapped[dict] = mapped_column(JSON, nullable=False)

class UpdateColumn(Base):
    __tablename__ = "update_column"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    field: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    update_time: Mapped[int] = mapped_column(BigInteger, nullable=False, default=lambda: int(time.time()), index=True)


class Essay(Base):
    __tablename__ = "essay"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    essay_type: Mapped[str] = mapped_column(String(25), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    brief: Mapped[str] = mapped_column(String(25), default="未在本站详细注册的界面", nullable=False)
    main_md: Mapped[str] = mapped_column(Text(), nullable=False)
    essay_date: Mapped[Date] = mapped_column(Date, nullable=False)
    is_public: Mapped[int] = mapped_column(Integer, default=1)
    tag_links: Mapped[List["EssayTag"]] = relationship(back_populates="essay")

    __table_args__ = (
        Index("idx_type_date", "essay_type", "essay_date", "id"),
    )


class Tag(Base):
    __tablename__ = "tag"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    essay_links: Mapped[List["EssayTag"]] = relationship(back_populates="tag")


class EssayTag(Base):
    __tablename__ = "essay_tag"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    essay_id: Mapped[int] = mapped_column(Integer, ForeignKey("essay.id", ondelete="CASCADE"))
    tag_id: Mapped[int] = mapped_column(Integer, ForeignKey("tag.id", ondelete="CASCADE"))

    essay: Mapped[Optional["Essay"]] = relationship(back_populates="tag_links")
    tag: Mapped[Optional["Tag"]] = relationship(back_populates="essay_links")

    __table_args__ = (
        UniqueConstraint("essay_id", "tag_id", name="uk_essay_tag"),
        Index("idx_tagid_essayid", "tag_id", "essay_id"),
    )
