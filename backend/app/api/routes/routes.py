# routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from ..crud.crud import create_reading, get_readings
from ..schemas.schemas import ReadingCreate, ReadingOut
from ..core.database.database import get_db

router = APIRouter(prefix="/energy", tags=["energy"])

@router.post("/readings", response_model=ReadingOut)
async def add_reading(reading: ReadingCreate, db: Session = Depends(get_db)):
    return create_reading(db, reading)

@router.get("/readings", response_model=list[ReadingOut])
async def read_readings(meter_id: int, start: datetime, end: datetime, db: Session = Depends(get_db)):
    readings = get_readings(db, meter_id, start, end)
    if not readings:
        raise HTTPException(status_code=404, detail="No readings found")
    return readings
