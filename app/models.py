from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .database import Base   # 👈 Base comes from database.py

class Weather(Base):
    __tablename__ = "weather"

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String, nullable=False)
    temperature = Column(Integer)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
