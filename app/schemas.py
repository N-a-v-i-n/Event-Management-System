from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, model_validator

class EventBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    location: str = Field(..., min_length=2, max_length=100)
    start_time: datetime
    end_time: datetime
    max_capacity: int = Field(gt=0, le=1000)

    @model_validator(mode="after")
    def check_dates(cls, values):
        if values.end_time <= values.start_time:
            raise ValueError("end_time must be after start_time")
        return values

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: int
    class Config:
        from_attributes = True  # Pydantic v2

class AttendeeBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr

class AttendeeCreate(AttendeeBase):
    pass

class AttendeeResponse(AttendeeBase):
    id: int
    class Config:
        from_attributes = True
