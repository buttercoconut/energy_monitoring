# routes/energy_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import pandas as pd
import statsmodels.api as sm

from ...core.database import get_db
from ..models.reading import Reading
from ..schemas.reading_schema import ReadingCreate, Reading

router = APIRouter(prefix="/energy", tags=["energy"])

@router.post("/readings", response_model=Reading)
def create_reading(reading: ReadingCreate, db: Session = Depends(get_db)):
    db_reading = Reading(**reading.dict())
    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)
    return db_reading

@router.get("/readings", response_model=list[Reading])
def get_readings(meter_id: int, start: datetime, end: datetime, db: Session = Depends(get_db)):
    readings = db.query(Reading).filter(
        Reading.meter_id == meter_id,
        Reading.timestamp >= start,
        Reading.timestamp <= end
    ).all()
    return readings

@router.get("/predict", response_model=dict)
def predict_next_hour(meter_id: int, db: Session = Depends(get_db)):
    # fetch last 24 hours of data
    end = datetime.utcnow()
    start = end - timedelta(hours=24)
    readings = db.query(Reading).filter(
        Reading.meter_id == meter_id,
        Reading.timestamp >= start,
        Reading.timestamp <= end
    ).order_by(Reading.timestamp).all()
    if not readings:
        raise HTTPException(status_code=404, detail="No readings found")
    df = pd.DataFrame([r.__dict__ for r in readings])
    df = df[['timestamp', 'value']].set_index('timestamp')
    df = df.asfreq('H')  # hourly frequency
    df = df.fillna(method='ffill')
    # ARIMA model
    model = sm.tsa.ARIMA(df['value'], order=(1,1,1))
    results = model.fit()
    forecast = results.forecast(steps=1)
    return {"timestamp": (end + timedelta(hours=1)).isoformat(), "forecast": forecast[0]}
