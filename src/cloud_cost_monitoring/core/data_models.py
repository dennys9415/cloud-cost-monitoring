"""Data models for cost analysis."""

from datetime import datetime
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field

class CostData(BaseModel):
    """Represents cost data from a cloud provider."""
    provider: str
    service: str
    cost: float
    currency: str = "USD"
    date: datetime
    region: Optional[str] = None
    resource_id: Optional[str] = None

class CostAnalysis(BaseModel):
    """Represents cost analysis results."""
    total_cost: float
    service_breakdown: Dict[str, Any] = Field(default_factory=dict)
    daily_averages: Dict[str, float] = Field(default_factory=dict)
    peak_costs: Dict[str, float] = Field(default_factory=dict)
    trends: Dict[str, Any] = Field(default_factory=dict)

class Alert(BaseModel):
    """Represents a cost alert."""
    id: str
    provider: str
    severity: str  # low, medium, high, critical
    message: str
    cost: float
    threshold: float
    timestamp: datetime
    acknowledged: bool = False

class Report(BaseModel):
    """Represents a cost report."""
    id: str
    period_start: datetime
    period_end: datetime
    total_cost: float
    provider_breakdown: Dict[str, float]
    recommendations: List[Dict[str, Any]]
    generated_at: datetime = Field(default_factory=datetime.now)