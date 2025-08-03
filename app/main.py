from fastapi import FastAPI
from .database import engine, Base
from .routes import events, attendees

app = FastAPI(title="Mini Event Management API")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(events.router)
app.include_router(attendees.router)
