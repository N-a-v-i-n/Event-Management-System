from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/events/{event_id}/attendees", tags=["Attendees"])

@router.post("/", response_model=schemas.AttendeeResponse)
async def register_attendee(event_id: int, attendee: schemas.AttendeeCreate, db: AsyncSession = Depends(get_db)):
    return await crud.register_attendee(db, event_id, attendee)

@router.get("/")
async def list_attendees(event_id: int, skip: int = 0, limit: int = 10, db: AsyncSession = Depends(get_db)):
    return await crud.get_attendees(db, event_id, skip, limit)
