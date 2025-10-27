"""Unit tests for cost analyzer."""

import pytest
from unittest.mock import Mock, AsyncMock, patch

from cloud_cost_monitoring.core.cost_analyzer import CostAnalyzer
from cloud_cost_monitoring.core.data_models import CostAnalysis

class TestCostAnalyzer:
    """Test cases for CostAnalyzer."""
    
    @pytest.mark.asyncio
    async def test_initialize_providers(self, sample_config):
        """Test provider initialization."""
        analyzer = CostAnalyzer(sample_config)
        
        # Should have all providers enabled in test config
        assert len(analyzer.providers) == 3
        provider_names = [p.name for p in analyzer.providers]
        assert 'aws' in provider_names
        assert 'azure' in provider_names
        assert 'gcp' in provider_names
    
    @pytest.mark.asyncio
    async def test_collect_all_costs(self, sample_config):
        """Test cost collection from all providers."""
        # Mock providers
        mock_aws_provider = Mock()
        mock_aws_provider.name = "aws"
        mock_aws_provider.validate_credentials = AsyncMock(return_value=True)
        mock_aws_provider.get_costs = AsyncMock(return_value=[])
        mock_aws_provider.get_service_costs = AsyncMock(return_value={"EC2": 100.0, "S3": 50.0})
        mock_aws_provider.get_daily_costs = AsyncMock(return_value={"2024-01-01": 75.0})
        
        mock_azure_provider = Mock()
        mock_azure_provider.name = "azure"
        mock_azure_provider.validate_credentials = AsyncMock(return_value=True)
        mock_azure_provider.get_costs = AsyncMock(return_value=[])
        mock_azure_provider.get_service_costs = AsyncMock(return_value={"Virtual Machines": 80.0})
        mock_azure_provider.get_daily_costs = AsyncMock(return_value={"2024-01-01": 80.0})
        
        analyzer = CostAnalyzer(sample_config)
        analyzer.providers = [mock_aws_provider, mock_azure_provider]
        
        cost_data = await analyzer.collect_all_costs()
        
        assert 'total_cost' in cost_data
        assert 'providers' in cost_data
        assert 'aws' in cost_data['providers']
        assert 'azure' in cost_data['providers']
        assert cost_data['total_cost'] == 230.0  # 150 (aws) + 80 (azure)
    
    @pytest.mark.asyncio
    async def test_collect_all_costs_with_failed_provider(self, sample_config):
        """Test cost collection when a provider fails."""
        # Mock providers - one successful, one failing
        mock_aws_provider = Mock()
        mock_aws_provider.name = "aws"
        mock_aws_provider.validate_credentials = AsyncMock(return_value=True)
        mock_aws_provider.get_costs = AsyncMock(return_value=[])
        mock_aws_provider.get_service_costs = AsyncMock(return_value={"EC2": 100.0})
        mock_aws_provider.get_daily_costs = AsyncMock(return_value={"2024-01-01": 100.0})
        
        mock_azure_provider = Mock()
        mock_azure_provider.name = "azure"
        mock_azure_provider.validate_credentials = AsyncMock(return_value=False)  # Invalid credentials
        mock_azure_provider.get_costs = AsyncMock(return_value=[])
        mock_azure_provider.get_service_costs = AsyncMock(return_value={})
        mock_azure_provider.get_daily_costs = AsyncMock(return_value={})
        
        analyzer = CostAnalyzer(sample_config)
        analyzer.providers = [mock_aws_provider, mock_azure_provider]
        
        cost_data = await analyzer.collect_all_costs()
        
        # Should only have AWS data
        assert 'aws' in cost_data['providers']
        assert 'azure' not in cost_data['providers']  # Azure should be skipped due to invalid credentials
        assert cost_data['total_cost'] == 100.0
    
    @pytest.mark.asyncio
    async def test_analyze_cost_trends(self, sample_config, sample_cost_data):
        """Test cost trend analysis."""
        analyzer = CostAnalyzer(sample_config)
        
        analysis = await analyzer.analyze_cost_trends(sample_cost_data)
        
        assert isinstance(analysis, CostAnalysis)
        assert analysis.total_cost == 1000.0
        assert 'aws' in analysis.service_breakdown
        assert 'azure' in analysis.service_breakdown
        
        # Check AWS analysis
        aws_analysis = analysis.service_breakdown['aws']
        assert aws_analysis['top_service'] == 'EC2'
        assert aws_analysis['top_service_cost'] == 400.0
        assert aws_analysis['total'] == 600.0
        
        # Check Azure analysis
        azure_analysis = analysis.service_breakdown['azure']
        assert azure_analysis['top_service'] == 'Virtual Machines'
        assert azure_analysis['top_service_cost'] == 300.0
        assert azure_analysis['total'] == 400.0
    
    @pytest.mark.asyncio
    async def test_analyze_cost_trends_empty_data(self, sample_config):
        """Test cost trend analysis with empty data."""
        analyzer = CostAnalyzer(sample_config)
        
        empty_cost_data = {
            'total_cost': 0.0,
            'providers': {}
        }
        
        analysis = await analyzer.analyze_cost_trends(empty_cost_data)
        
        assert analysis.total_cost == 0.0
        assert analysis.service_breakdown == {}
        assert analysis.daily_averages == {}
        assert analysis.peak_costs == {}
    
    @pytest.mark.asyncio
    async def test_get_cost_optimization_recommendations(self, sample_config, sample_cost_data):
        """Test cost optimization recommendations."""
        analyzer = CostAnalyzer(sample_config)
        
        recommendations = await analyzer.get_cost_optimization_recommendations(sample_cost_data)
        
        # Should have recommendations for high-cost services
        assert len(recommendations) > 0
        
        # Check recommendation structure
        for recommendation in recommendations:
            assert 'provider' in recommendation
            assert 'service' in recommendation
            assert 'cost' in recommendation
            assert 'recommendation' in recommendation
            assert 'priority' in recommendation
    
    @pytest.mark.asyncio
    async def test_get_cost_optimization_recommendations_no_high_cost(self, sample_config):
        """Test recommendations when no services are high cost."""
        low_cost_data = {
            'total_cost': 1000.0,
            'providers': {
                'aws': {
                    'total_cost': 1000.0,
                    'services': {
                        'EC2': 150.0,  # 15% of total - below threshold
                        'S3': 100.0,   # 10% of total
                        'RDS': 100.0,  # 10% of total
                        'Other': 650.0 # 65% of total (but spread across many services)
                    }
                }
            }
        }
        
        analyzer = CostAnalyzer(sample_config)
        
        recommendations = await analyzer.get_cost_optimization_recommendations(low_cost_data)
        
        # Should have no recommendations since no service exceeds 20% threshold
        assert len(recommendations) == 0