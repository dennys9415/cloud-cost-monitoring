"""GCP cost provider implementation."""

import asyncio
import logging
from datetime import datetime
from typing import List, Dict, Any

from google.cloud import billing_v1
from google.oauth2 import service_account

from ..base import CloudProvider
from .billing import GCPBilling

logger = logging.getLogger(__name__)

class GCPProvider(CloudProvider):
    """GCP cloud cost provider."""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.name = "gcp"
        self.project_id = config.get('project_id')
        self.billing = GCPBilling(config)
        
    async def get_costs(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        """Get GCP costs for date range."""
        try:
            return await self.billing.get_costs(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting GCP costs: {e}")
            return []
    
    async def get_service_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get GCP costs grouped by service."""
        try:
            return await self.billing.get_costs_by_service(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting GCP service costs: {e}")
            return {}
    
    async def get_daily_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get GCP daily costs."""
        try:
            return await self.billing.get_daily_costs(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting GCP daily costs: {e}")
            return {}
    
    async def validate_credentials(self) -> bool:
        """Validate GCP credentials."""
        try:
            return await self.billing.validate_credentials()
        except Exception as e:
            logger.error(f"GCP credential validation failed: {e}")
            return False