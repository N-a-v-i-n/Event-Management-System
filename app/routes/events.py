from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/events", tags=["Events"])

@router.post("/", response_model=schemas.EventResponse)
async def create_event(event: schemas.EventCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_event(db, event)

@router.get("/", response_model=list[schemas.EventResponse])
async def list_events(db: AsyncSession = Depends(get_db)):
    return await crud.get_upcoming_events(db)
