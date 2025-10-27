"""Azure cost provider implementation."""

import asyncio
import logging
from datetime import datetime
from typing import List, Dict, Any

from azure.identity import ClientSecretCredential
from azure.mgmt.costmanagement import CostManagementClient
from azure.core.exceptions import ResourceNotFoundError

from ..base import CloudProvider
from .cost_management import AzureCostManagement

logger = logging.getLogger(__name__)

class AzureProvider(CloudProvider):
    """Azure cloud cost provider."""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.name = "azure"
        self.subscription_id = config.get('subscription_id')
        self.cost_management = AzureCostManagement(config)
        
    async def get_costs(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        """Get Azure costs for date range."""
        try:
            return await self.cost_management.get_costs(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting Azure costs: {e}")
            return []
    
    async def get_service_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get Azure costs grouped by service."""
        try:
            return await self.cost_management.get_costs_by_service(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting Azure service costs: {e}")
            return {}
    
    async def get_daily_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get Azure daily costs."""
        try:
            return await self.cost_management.get_daily_costs(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting Azure daily costs: {e}")
            return {}
    
    async def validate_credentials(self) -> bool:
        """Validate Azure credentials."""
        try:
            return await self.cost_management.validate_credentials()
        except Exception as e:
            logger.error(f"Azure credential validation failed: {e}")
            return False