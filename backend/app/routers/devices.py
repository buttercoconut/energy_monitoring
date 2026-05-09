# Device router – CRUD operations
# -------------------------------------

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from .database import SessionLocal
from .models import Device
from .schemas import DeviceCreate, DeviceOut
from .auth import get_current_active_user

router = APIRouter()

# Dependency to get DB session
async def get_db():
    async with SessionLocal() as session:
        yield session

@router.post("/", response_model=DeviceOut, status_code=status.HTTP_201_CREATED)
async def create_device(
    device_in: DeviceCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    # Check for duplicate device_id
    result = await db.execute(select(Device).where(Device.device_id == device_in.device_id))
    existing = result.scalars().first()
    if existing:
        raise HTTPException(status_code=400, detail="Device ID already registered")
    device = Device(**device_in.dict())
    db.add(device)
    await db.commit()
    await db.refresh(device)
    return device

@router.get("/", response_model=list[DeviceOut])
async def read_devices(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    result = await db.execute(select(Device).offset(skip).limit(limit))
    devices = result.scalars().all()
    return devices

@router.get("/{device_id}", response_model=DeviceOut)
async def read_device(
    device_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    result = await db.execute(select(Device).where(Device.id == device_id))
    device = result.scalars().first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return device

@router.put("/{device_id}", response_model=DeviceOut)
async def update_device(
    device_id: int,
    device_in: DeviceCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    result = await db.execute(select(Device).where(Device.id == device_id))
    device = result.scalars().first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    for var, value in device_in.dict(exclude_unset=True).items():
        setattr(device, var, value)
    db.add(device)
    await db.commit()
    await db.refresh(device)
    return device

@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_device(
    device_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_active_user),
):
    result = await db.execute(select(Device).where(Device.id == device_id))
    device = result.scalars().first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    await db.delete(device)
    await db.commit()
    return None
