# Pydantic schemas for request/response validation
# -------------------------------------

from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class DeviceCreate(BaseModel):
    device_id: str = Field(..., example="device-123")
    name: Optional[str] = Field(None, example="Living Room Meter")
    location: Optional[str] = Field(None, example="Living Room")

class DeviceOut(BaseModel):
    id: int
    device_id: str
    name: Optional[str]
    location: Optional[str]

    class Config:
        orm_mode = True

class ReadingCreate(BaseModel):
    device_id: int
    timestamp: datetime
    power: float

class ReadingOut(BaseModel):
    id: int
    device_id: int
    timestamp: datetime
    power: float

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
