# schemas/reading_schema.py
from pydantic import BaseModel
from datetime import datetime

class ReadingBase(BaseModel):
    meter_id: int
    timestamp: datetime
    energy_kwh: float

    class Config:
        orm_mode = True

class ReadingCreate(ReadingBase):
    pass

class ReadingRead(ReadingBase):
    id: int

    class Config:
        orm_mode = True
