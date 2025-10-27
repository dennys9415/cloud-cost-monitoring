"""AWS Cost Explorer implementation."""

import asyncio
import logging
from datetime import datetime
from typing import List, Dict, Any

import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)

class AWSCostExplorer:
    """Wrapper for AWS Cost Explorer API."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.client = boto3.client('ce', **self._get_client_config())
    
    def _get_client_config(self) -> Dict[str, Any]:
        """Get boto3 client configuration."""
        config = {}
        if 'access_key_id' in self.config and 'secret_access_key' in self.config:
            config['aws_access_key_id'] = self.config['access_key_id']
            config['aws_secret_access_key'] = self.config['secret_access_key']
        if 'region' in self.config:
            config['region_name'] = self.config['region']
        return config
    
    async def get_cost_and_usage(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        """Get cost and usage data from AWS Cost Explorer."""
        try:
            response = self.client.get_cost_and_usage(
                TimePeriod={
                    'Start': start_date.strftime('%Y-%m-%d'),
                    'End': end_date.strftime('%Y-%m-%d')
                },
                Granularity='DAILY',
                Metrics=['UnblendedCost', 'UsageQuantity'],
                GroupBy=[
                    {'Type': 'DIMENSION', 'Key': 'SERVICE'},
                    {'Type': 'DIMENSION', 'Key': 'REGION'}
                ]
            )
            
            results = []
            for result in response.get('ResultsByTime', []):
                for group in result.get('Groups', []):
                    cost_amount = float(group['Metrics']['UnblendedCost']['Amount'])
                    if cost_amount > 0:  # Only include non-zero costs
                        results.append({
                            'date': result['TimePeriod']['Start'],
                            'service': group['Keys'][0],
                            'region': group['Keys'][1],
                            'cost': cost_amount,
                            'currency': group['Metrics']['UnblendedCost']['Unit'],
                            'usage': float(group['Metrics']['UsageQuantity']['Amount'])
                        })
            
            return results
            
        except ClientError as e:
            logger.error(f"AWS Cost Explorer error: {e}")
            raise
    
    async def get_costs_by_service(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get costs grouped by service."""
        costs = await self.get_cost_and_usage(start_date, end_date)
        service_costs = {}
        
        for cost_data in costs:
            service = cost_data['service']
            service_costs[service] = service_costs.get(service, 0) + cost_data['cost']
        
        return service_costs
    
    async def get_daily_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, float]:
        """Get daily costs."""
        costs = await self.get_cost_and_usage(start_date, end_date)
        daily_costs = {}
        
        for cost_data in costs:
            date = cost_data['date']
            daily_costs[date] = daily_costs.get(date, 0) + cost_data['cost']
        
        return daily_costs
    
    async def get_ec2_costs(self, start_date: datetime, end_date: datetime) -> Dict[str, Any]:
        """Get EC2 specific cost breakdown."""
        try:
            response = self.client.get_cost_and_usage(
                TimePeriod={
                    'Start': start_date.strftime('%Y-%m-%d'),
                    'End': end_date.strftime('%Y-%m-%d')
                },
                Granularity='DAILY',
                Metrics=['UnblendedCost'],
                Filter={
                    'Dimensions': {
                        'Key': 'SERVICE',
                        'Values': ['Amazon Elastic Compute Cloud - Compute']
                    }
                },
                GroupBy=[
                    {'Type': 'DIMENSION', 'Key': 'INSTANCE_TYPE'},
                    {'Type': 'DIMENSION', 'Key': 'REGION'}
                ]
            )
            
            return self._parse_ec2_costs(response)
            
        except ClientError as e:
            logger.error(f"Error getting EC2 costs: {e}")
            return {}
    
    def _parse_ec2_costs(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """Parse EC2 cost response."""
        # Implementation for parsing EC2 costs
        return {}