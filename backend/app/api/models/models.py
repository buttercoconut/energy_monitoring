# models.py
from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from ..core.database.database import Base

class Meter(Base):
    __tablename__ = "meters"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    readings = relationship("Reading", back_populates="meter")

class Reading(Base):
    __tablename__ = "readings"
    id = Column(Integer, primary_key=True, index=True)
    meter_id = Column(Integer, ForeignKey("meters.id"))
    timestamp = Column(DateTime, index=True)
    value = Column(Float)
    meter = relationship("Meter", back_populates="readings")
