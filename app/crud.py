from datetime import timezone
import pytz
from fastapi import HTTPException
from sqlalchemy.future import select
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from . import models, schemas

# Timezone helpers
IST = pytz.timezone("Asia/Kolkata")

def to_utc_naive(dt):
    """Convert aware datetime to naive UTC datetime."""
    if dt.tzinfo is None:
        raise HTTPException(status_code=400, detail="Datetime must include timezone info (e.g., '2025-08-05T14:00:00+05:30')")
    return dt.astimezone(timezone.utc).replace(tzinfo=None)

def utc_to_ist(dt):
    """Convert naive UTC datetime to IST."""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(IST)

# Create Event
async def create_event(db, event: schemas.EventCreate):
    start_utc = to_utc_naive(event.start_time)
    end_utc = to_utc_naive(event.end_time)

    db_event = models.Event(
        name=event.name,
        location=event.location,
        start_time=start_utc,
        end_time=end_utc,
        max_capacity=event.max_capacity
    )
    db.add(db_event)
    await db.commit()
    await db.refresh(db_event)
    return db_event

# Get Events (converted to IST)
async def get_upcoming_events(db):
    result = await db.execute(select(models.Event))
    events = result.scalars().all()

    for ev in events:
        ev.start_time = utc_to_ist(ev.start_time)
        ev.end_time = utc_to_ist(ev.end_time)

    return events

# Register Attendee
async def register_attendee(db, event_id: int, attendee: schemas.AttendeeCreate):
    event = await db.get(models.Event, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    # Check capacity
    count_result = await db.execute(
        select(func.count(models.Attendee.id)).where(models.Attendee.event_id == event_id)
    )
    if count_result.scalar() >= event.max_capacity:
        raise HTTPException(status_code=400, detail="Event is fully booked")

    # Add attendee
    db_attendee = models.Attendee(**attendee.dict(), event_id=event_id)
    db.add(db_attendee)

    try:
        await db.commit()
        await db.refresh(db_attendee)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="Attendee already registered")

    return db_attendee

# Get Attendees with pagination
async def get_attendees(db, event_id: int, skip=0, limit=10):
    total_result = await db.execute(
        select(func.count(models.Attendee.id)).where(models.Attendee.event_id == event_id)
    )
    total = total_result.scalar()

    result = await db.execute(
        select(models.Attendee)
        .where(models.Attendee.event_id == event_id)
        .offset(skip)
        .limit(limit)
    )
    attendees = result.scalars().all()

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "attendees": attendees
    }
