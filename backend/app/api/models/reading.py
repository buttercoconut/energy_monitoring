# models/reading.py
from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class Reading(Base):
    __tablename__ = "readings"
    id = Column(Integer, primary_key=True, index=True)
    meter_id = Column(Integer, ForeignKey("meters.id"), nullable=False)
    timestamp = Column(DateTime, index=True, nullable=False)
    energy_kwh = Column(Float, nullable=False)

    meter = relationship("Meter", back_populates="readings")
