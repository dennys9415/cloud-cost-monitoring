"""Unit tests for cloud providers."""

import pytest
from unittest.mock import Mock, patch, AsyncMock
import json

from cloud_cost_monitoring.providers.aws.aws_provider import AWSProvider

class TestAWSProvider:
    """Test cases for AWSProvider."""
    
    @pytest.mark.asyncio
    async def test_validate_credentials(self):
        """Test credential validation."""
        config = {
            'access_key_id': 'test-key',
            'secret_access_key': 'test-secret'
        }
        
        provider = AWSProvider(config)
        
        with patch('boto3.client') as mock_client:
            mock_sts = Mock()
            mock_sts.get_caller_identity.return_value = {'UserId': 'test-user'}
            mock_client.return_value = mock_sts
            
            result = await provider.validate_credentials()
            
            assert result is True
            mock_client.assert_called_with('sts')
    
    @pytest.mark.asyncio
    async def test_get_costs(self, sample_aws_data):
        """Test cost retrieval from AWS."""
        config = {
            'access_key_id': 'test-key',
            'secret_access_key': 'test-secret',
            'regions': ['us-east-1']
        }
        
        provider = AWSProvider(config)
        
        with patch.object(provider.cost_explorer, 'get_cost_and_usage') as mock_get_costs:
            mock_get_costs.return_value = [
                {
                    'date': '2024-01-01',
                    'service': 'EC2',
                    'region': 'us-east-1',
                    'cost': 85.25,
                    'currency': 'USD',
                    'usage': 340.0
                }
            ]
            
            from datetime import datetime
            start_date = datetime(2024, 1, 1)
            end_date = datetime(2024, 1, 2)
            
            costs = await provider.get_costs(start_date, end_date)
            
            assert len(costs) == 1
            assert costs[0]['service'] == 'EC2'
            assert costs[0]['cost'] == 85.25
    
    @pytest.mark.asyncio
    async def test_get_service_costs(self):
        """Test service cost aggregation."""
        config = {
            'access_key_id': 'test-key',
            'secret_access_key': 'test-secret',
            'regions': ['us-east-1']
        }
        
        provider = AWSProvider(config)
        
        with patch.object(provider.cost_explorer, 'get_costs_by_service') as mock_get_service_costs:
            mock_get_service_costs.return_value = {
                'EC2': 400.0,
                'S3': 200.0,
                'RDS': 150.0
            }
            
            from datetime import datetime
            start_date = datetime(2024, 1, 1)
            end_date = datetime(2024, 1, 2)
            
            service_costs = await provider.get_service_costs(start_date, end_date)
            
            assert 'EC2' in service_costs
            assert service_costs['EC2'] == 400.0
            assert sum(service_costs.values()) == 750.0
    
    @pytest.mark.asyncio
    async def test_get_daily_costs(self):
        """Test daily cost aggregation."""
        config = {
            'access_key_id': 'test-key',
            'secret_access_key': 'test-secret',
            'regions': ['us-east-1']
        }
        
        provider = AWSProvider(config)
        
        with patch.object(provider.cost_explorer, 'get_daily_costs') as mock_get_daily_costs:
            mock_get_daily_costs.return_value = {
                '2024-01-01': 150.0,
                '2024-01-02': 165.0,
                '2024-01-03': 142.0
            }
            
            from datetime import datetime
            start_date = datetime(2024, 1, 1)
            end_date = datetime(2024, 1, 4)
            
            daily_costs = await provider.get_daily_costs(start_date, end_date)
            
            assert '2024-01-01' in daily_costs
            assert daily_costs['2024-01-01'] == 150.0
            assert len(daily_costs) == 3
    
    def test_get_last_30_days_range(self):
        """Test date range calculation."""
        config = {
            'access_key_id': 'test-key',
            'secret_access_key': 'test-secret',
            'regions': ['us-east-1']
        }
        
        provider = AWSProvider(config)
        
        start_date, end_date = provider.get_last_30_days_range()
        
        # Check that the range is approximately 30 days
        date_diff = end_date - start_date
        assert date_diff.days == 30
    
    @pytest.mark.asyncio
    async def test_validate_credentials_failure(self):
        """Test credential validation failure."""
        config = {
            'access_key_id': 'invalid-key',
            'secret_access_key': 'invalid-secret'
        }
        
        provider = AWSProvider(config)
        
        with patch('boto3.client') as mock_client:
            mock_sts = Mock()
            mock_sts.get_caller_identity.side_effect = Exception("Invalid credentials")
            mock_client.return_value = mock_sts
            
            result = await provider.validate_credentials()
            
            assert result is False