# ARIMA router – simple forecasting endpoint
# -------------------------------------

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from .database import SessionLocal
from .models import Reading
from .schemas import ReadingOut
from .auth import get_current_active_user
import numpy as np
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

router = APIRouter()

async def get_db():
    async with SessionLocal() as session:
        yield session

@router.post("/forecast", response_model=list[float])
async def forecast_power(
    device_id: int,
    steps: int = 24,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    # Retrieve last 24 hours of data
    stmt = select(Reading).where(Reading.device_id == device_id).order_by(Reading.timestamp.desc()).limit(24)
    result = await db.execute(stmt)
    readings = result.scalars().all()
    if not readings:
        raise HTTPException(status_code=404, detail="No readings for device")
    # Build time series
    df = pd.DataFrame(
        {
            "timestamp": [r.timestamp for r in readings],
            "power": [r.power for r in readings],
        }
    ).sort_values("timestamp")
    ts = df.set_index("timestamp")["power"]
    # Fit ARIMA model
    try:
        model = ARIMA(ts, order=(1, 1, 1))
        model_fit = model.fit()
        forecast = model_fit.forecast(steps=steps)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"ARIMA failed: {e}")
    return forecast.tolist()
