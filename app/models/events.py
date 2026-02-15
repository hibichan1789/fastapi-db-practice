# app/models/events.py
from sqlmodel import SQLModel, Field
from typing import Optional
from enum import Enum
from datetime import datetime

# enumを決めておけばいい感じにできる
class Status(str, Enum):
    draft = "draft"
    published = "published"
    cancelled = "cancelled"

class EventBase(SQLModel):
    name:str = Field(..., min_length=3, max_length=50)
    event_date:datetime = Field(...)
    location:str = Field(...)
    max_attendees:int = Field(..., ge=1)
    status:Status = Field(...)

class Event(EventBase, table=True):
    id:Optional[int] = Field(default=None, primary_key=True)

class RequestEvent(EventBase):
    pass

class ResponseEvent(EventBase):
    id:int

class PatchEvent(SQLModel):
    name:Optional[str] = Field(default=None, min_length=3, max_length=50)
    event_date:Optional[datetime] = Field(default=None)
    location:Optional[str] = Field(default=None)
    max_attendees:Optional[int] = Field(default=None, ge=1)
    status:Optional[Status] = Field(default=None)