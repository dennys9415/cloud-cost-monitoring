"""API request/response models."""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class CostResponse(BaseModel):
    total_cost: float
    providers: Dict[str, Any]
    period: Dict[str, str]

class AlertResponse(BaseModel):
    id: str
    provider: str
    severity: str
    message: str
    cost: float
    threshold: float
    timestamp: datetime
    acknowledged: bool

class ReportResponse(BaseModel):
    id: str
    period_start: datetime
    period_end: datetime
    total_cost: float
    provider_breakdown: Dict[str, float]
    recommendations: List[Dict[str, Any]]
    generated_at: datetime

class HealthResponse(BaseModel):
    status: str
    timestamp: str