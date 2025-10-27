"""Database models."""

from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class CostRecord(Base):
    """Model for storing cost records."""
    __tablename__ = "cost_records"
    
    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String, index=True)
    service = Column(String, index=True)
    cost = Column(Float)
    currency = Column(String, default="USD")
    date = Column(DateTime, index=True)
    region = Column(String)
    resource_id = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class AlertRecord(Base):
    """Model for storing alert records."""
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    alert_id = Column(String, unique=True, index=True)
    provider = Column(String, index=True)
    severity = Column(String)
    message = Column(Text)
    cost = Column(Float)
    threshold = Column(Float)
    acknowledged = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    acknowledged_at = Column(DateTime, nullable=True)

class ReportRecord(Base):
    """Model for storing report records."""
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(String, unique=True, index=True)
    period_start = Column(DateTime)
    period_end = Column(DateTime)
    total_cost = Column(Float)
    report_data = Column(Text)  # JSON data
    created_at = Column(DateTime, default=datetime.utcnow)