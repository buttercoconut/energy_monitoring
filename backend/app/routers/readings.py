# Reading router – ingest and query power data
# -------------------------------------

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from .database import SessionLocal
from .models import Reading, Device
from .schemas import ReadingCreate, ReadingOut
from .auth import get_current_active_user

router = APIRouter()

async def get_db():
    async with SessionLocal() as session:
        yield session

@router.post("/", response_model=ReadingOut, status_code=status.HTTP_201_CREATED)
async def create_reading(
    reading_in: ReadingCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    # Verify device exists
    result = await db.execute(select(Device).where(Device.id == reading_in.device_id))
    device = result.scalars().first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    reading = Reading(**reading_in.dict())
    db.add(reading)
    await db.commit()
    await db.refresh(reading)
    return reading

@router.get("/", response_model=list[ReadingOut])
async def read_readings(
    device_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    stmt = select(Reading)
    if device_id:
        stmt = stmt.where(Reading.device_id == device_id)
    stmt = stmt.offset(skip).limit(limit)
    result = await db.execute(stmt)
    readings = result.scalars().all()
    return readings

@router.get("/{reading_id}", response_model=ReadingOut)
async def read_reading(
    reading_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    result = await db.execute(select(Reading).where(Reading.id == reading_id))
    reading = result.scalars().first()
    if not reading:
        raise HTTPException(status_code=404, detail="Reading not found")
    return reading
