"""Database CRUD operations."""

from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from .models import CostRecord, AlertRecord, ReportRecord

# Cost record operations
def create_cost_record(db: Session, cost_data: dict) -> CostRecord:
    """Create a new cost record."""
    record = CostRecord(**cost_data)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

def get_cost_records(
    db: Session,
    provider: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    limit: int = 100
) -> List[CostRecord]:
    """Get cost records with optional filters."""
    query = db.query(CostRecord)
    
    if provider:
        query = query.filter(CostRecord.provider == provider)
    if start_date:
        query = query.filter(CostRecord.date >= start_date)
    if end_date:
        query = query.filter(CostRecord.date <= end_date)
    
    return query.order_by(CostRecord.date.desc()).limit(limit).all()

# Alert operations
def create_alert_record(db: Session, alert_data: dict) -> AlertRecord:
    """Create a new alert record."""
    record = AlertRecord(**alert_data)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

def get_alerts(
    db: Session,
    acknowledged: Optional[bool] = None,
    severity: Optional[str] = None,
    limit: int = 100
) -> List[AlertRecord]:
    """Get alert records with optional filters."""
    query = db.query(AlertRecord)
    
    if acknowledged is not None:
        query = query.filter(AlertRecord.acknowledged == acknowledged)
    if severity:
        query = query.filter(AlertRecord.severity == severity)
    
    return query.order_by(AlertRecord.created_at.desc()).limit(limit).all()

# Report operations
def create_report_record(db: Session, report_data: dict) -> ReportRecord:
    """Create a new report record."""
    record = ReportRecord(**report_data)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

def get_reports(
    db: Session,
    limit: int = 50
) -> List[ReportRecord]:
    """Get report records."""
    return db.query(ReportRecord).order_by(ReportRecord.created_at.desc()).limit(limit).all()