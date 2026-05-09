# crud.py
from sqlalchemy.orm import Session
from datetime import datetime
from ..models.models import Reading
from ..schemas.schemas import ReadingCreate


def create_reading(db: Session, reading: ReadingCreate):
    db_reading = Reading(**reading.dict())
    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)
    return db_reading


def get_readings(db: Session, meter_id: int, start: datetime, end: datetime):
    return db.query(Reading).filter(
        Reading.meter_id == meter_id,
        Reading.timestamp >= start,
        Reading.timestamp <= end
    ).all()
