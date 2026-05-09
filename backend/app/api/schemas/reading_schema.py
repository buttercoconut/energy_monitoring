from pydantic import BaseModel
from datetime import datetime

class ReadingBase(BaseModel):
    meter_id: int
    timestamp: datetime
    value: float

class ReadingCreate(ReadingBase):
    pass

class ReadingRead(ReadingBase):
    id: int

    class Config:
        orm_mode = True
