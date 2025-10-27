"""Base class for cloud providers."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from datetime import datetime, timedelta

class CloudProvider(ABC):
    """Abstract base class for cloud cost providers."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.name = "base"
    
    @abstractmethod
    async def get_costs(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        """Get costs for the specified date range."""
        pass
    
    @abstractmethod
    async def get_service_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get costs grouped by service."""
        pass
    
    @abstractmethod
    async def get_daily_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get daily costs for the date range."""
        pass
    
    @abstractmethod
    async def validate_credentials(self) -> bool:
        """Validate provider credentials."""
        pass
    
    def get_last_30_days_range(self):
        """Get date range for last 30 days."""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        return start_date, end_date