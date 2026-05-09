# routes/energy_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import pandas as pd
import statsmodels.api as sm

from ...core.database import get_db
from ..models.reading import Reading
from ..schemas.reading_schema import ReadingRead, ReadingCreate

router = APIRouter(prefix="/energy", tags=["energy"])

@router.post("/readings", response_model=ReadingRead)
def create_reading(reading: ReadingCreate, db: Session = Depends(get_db)):
    db_reading = Reading(**reading.dict())
    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)
    return db_reading

@router.get("/readings", response_model=list[ReadingRead])
def get_readings(meter_id: int, start: datetime, end: datetime, db: Session = Depends(get_db)):
    readings = db.query(Reading).filter(
        Reading.meter_id == meter_id,
        Reading.timestamp >= start,
        Reading.timestamp <= end
    ).all()
    return readings

@router.get("/predict", response_model=dict)
def predict_energy(meter_id: int, days_ahead: int = 1, db: Session = Depends(get_db)):
    # Retrieve last 30 days of data
    end = datetime.utcnow()
    start = end - timedelta(days=30)
    readings = db.query(Reading).filter(
        Reading.meter_id == meter_id,
        Reading.timestamp >= start,
        Reading.timestamp <= end
    ).order_by(Reading.timestamp).all()
    if not readings:
        raise HTTPException(status_code=404, detail="No readings found")
    df = pd.DataFrame([r.__dict__ for r in readings])
    df.set_index("timestamp", inplace=True)
    ts = df["energy_kwh"]
    # Fit ARIMA(1,1,1) as example
    model = sm.tsa.ARIMA(ts, order=(1,1,1))
    results = model.fit()
    forecast = results.forecast(steps=days_ahead)
    return {"forecast": forecast.tolist()}
