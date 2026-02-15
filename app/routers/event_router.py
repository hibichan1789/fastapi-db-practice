# app/routers/event_router.py
from fastapi import APIRouter, Depends, Query, Path, HTTPException
from typing import Optional
from ..models.events import Event, RequestEvent, ResponseEvent, Status, PatchEvent
from sqlmodel import Session, select
from ..database import get_session
from datetime import datetime
from zoneinfo import ZoneInfo
event_router = APIRouter(prefix="/events", tags=["events"])

@event_router.post("", response_model=ResponseEvent, status_code=201)
def register_event(
    request_event:RequestEvent,
    session:Session=Depends(get_session)
    ):
    db_event = Event.model_validate(request_event)
    session.add(db_event)
    session.commit()
    session.refresh(db_event)
    return db_event

@event_router.get("", response_model=list[ResponseEvent])
def get_events(
    status:Optional[Status]=Query(default=None),
    session:Session=Depends(get_session)
    ):
    query = select(Event)
    if status is not None:
        query = query.where(Event.status == status)
    db_events = session.exec(query).all()
    return db_events

@event_router.get("/upcoming", response_model=list[ResponseEvent])
def get_upcoming_events(
    session:Session=Depends(get_session)
    ):
    now = datetime.now(ZoneInfo("Asia/Tokyo"))
    upcoming_events = session.exec(select(Event).where(Event.event_date >= now)).all()
    return upcoming_events

@event_router.patch("/{event_id}", response_model=ResponseEvent)
def patch_event(
    patch_event:PatchEvent,
    event_id:int=Path(..., ge=1),
    session:Session=Depends(get_session)
    ):
    target_event = session.get(Event, event_id)
    if not target_event:
        raise HTTPException(status_code=404, detail="event not found")
    patch_dic = patch_event.model_dump(exclude_unset=True)
    target_event.sqlmodel_update(patch_dic)
    session.add(target_event)
    session.commit()
    return target_event

@event_router.delete("/{event_id}", status_code=204)
def delete_event(
    event_id:int=Path(..., ge=1),
    session:Session=Depends(get_session)
    ):
    target_event = session.get(Event, event_id)
    if not target_event:
        raise HTTPException(status_code=404, detail="event not found")
    session.delete(target_event)
    session.commit()
    return