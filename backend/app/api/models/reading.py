# models/reading.py
from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from ..core.database import Base

class Reading(Base):
    __tablename__ = "readings"

    id = Column(Integer, primary_key=True, index=True)
    meter_id = Column(Integer, index=True)
    timestamp = Column(DateTime, index=True)
    value = Column(Float)

    # relationships can be added if needed
