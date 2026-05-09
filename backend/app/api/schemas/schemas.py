# schemas.py
from pydantic import BaseModel
from datetime import datetime

class ReadingCreate(BaseModel):
    meter_id: int
    timestamp: datetime
    value: float

class ReadingOut(BaseModel):
    id: int
    meter_id: int
    timestamp: datetime
    value: float

    class Config:
        orm_mode = True
