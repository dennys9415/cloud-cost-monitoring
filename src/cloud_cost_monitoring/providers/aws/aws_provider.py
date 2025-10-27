"""AWS cost provider implementation."""

import asyncio
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any

import boto3
from botocore.exceptions import ClientError, BotoCoreError

from ..base import CloudProvider
from .cost_explorer import AWSCostExplorer

logger = logging.getLogger(__name__)

class AWSProvider(CloudProvider):
    """AWS cloud cost provider."""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.name = "aws"
        self.regions = config.get('regions', ['us-east-1'])
        self.cost_explorer = AWSCostExplorer(config)
        
    async def get_costs(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        """Get AWS costs for date range."""
        try:
            return await self.cost_explorer.get_cost_and_usage(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting AWS costs: {e}")
            return []
    
    async def get_service_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get AWS costs grouped by service."""
        try:
            return await self.cost_explorer.get_costs_by_service(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting AWS service costs: {e}")
            return {}
    
    async def get_daily_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get AWS daily costs."""
        try:
            return await self.cost_explorer.get_daily_costs(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting AWS daily costs: {e}")
            return {}
    
    async def validate_credentials(self) -> bool:
        """Validate AWS credentials."""
        try:
            sts = boto3.client('sts')
            sts.get_caller_identity()
            return True
        except (ClientError, BotoCoreError) as e:
            logger.error(f"AWS credential validation failed: {e}")
            return False
    
    async def get_ec2_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, Any]:
        """Get EC2 specific costs."""
        try:
            return await self.cost_explorer.get_ec2_costs(start_date, end_date)
        except Exception as e:
            logger.error(f"Error getting EC2 costs: {e}")
            return {}