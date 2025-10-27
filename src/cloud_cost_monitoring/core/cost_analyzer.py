"""Cost analysis engine."""

import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional

from ..providers import AWSProvider, AzureProvider, GCPProvider
from .data_models import CostData, CostAnalysis

logger = logging.getLogger(__name__)

class CostAnalyzer:
    """Analyzes cloud costs and provides insights."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.providers = self._initialize_providers()
    
    def _initialize_providers(self) -> List[Any]:
        """Initialize cloud providers based on configuration."""
        providers = []
        
        aws_config = self.config.get('cloud_providers', {}).get('aws', {})
        if aws_config.get('enabled', False):
            providers.append(AWSProvider(aws_config))
        
        azure_config = self.config.get('cloud_providers', {}).get('azure', {})
        if azure_config.get('enabled', False):
            providers.append(AzureProvider(azure_config))
        
        gcp_config = self.config.get('cloud_providers', {}).get('gcp', {})
        if gcp_config.get('enabled', False):
            providers.append(GCPProvider(gcp_config))
        
        return providers
    
    async def collect_all_costs(self) -> Dict[str, Any]:
        """Collect costs from all configured providers."""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        
        all_costs = {}
        total_cost = 0
        
        for provider in self.providers:
            try:
                provider_name = provider.name
                logger.info(f"Collecting costs from {provider_name}")
                
                # Validate credentials first
                if not await provider.validate_credentials():
                    logger.warning(f"Invalid credentials for {provider_name}")
                    continue
                
                # Get costs
                costs = await provider.get_costs(start_date, end_date)
                service_costs = await provider.get_service_costs(start_date, end_date)
                daily_costs = await provider.get_daily_costs(start_date, end_date)
                
                provider_total = sum(service_costs.values())
                total_cost += provider_total
                
                all_costs[provider_name] = {
                    'total_cost': provider_total,
                    'services': service_costs,
                    'daily_costs': daily_costs,
                    'raw_data': costs
                }
                
                logger.info(f"Collected {provider_total:.2f} from {provider_name}")
                
            except Exception as e:
                logger.error(f"Error collecting costs from {provider.name}: {e}")
        
        return {
            'total_cost': total_cost,
            'providers': all_costs,
            'period': {
                'start': start_date.isoformat(),
                'end': end_date.isoformat()
            }
        }
    
    async def analyze_cost_trends(self, cost_data: Dict[str, Any]) -> CostAnalysis:
        """Analyze cost trends and patterns."""
        total_cost = cost_data['total_cost']
        providers_data = cost_data['providers']
        
        analysis = CostAnalysis(total_cost=total_cost)
        
        for provider_name, provider_data in providers_data.items():
            # Analyze service distribution
            services = provider_data['services']
            if services:
                top_service = max(services.items(), key=lambda x: x[1])
                analysis.service_breakdown[provider_name] = {
                    'top_service': top_service[0],
                    'top_service_cost': top_service[1],
                    'total': provider_data['total_cost']
                }
            
            # Analyze daily trends
            daily_costs = provider_data['daily_costs']
            if daily_costs:
                daily_values = list(daily_costs.values())
                if len(daily_values) > 1:
                    avg_daily = sum(daily_values) / len(daily_values)
                    max_daily = max(daily_values)
                    analysis.daily_averages[provider_name] = avg_daily
                    analysis.peak_costs[provider_name] = max_daily
        
        return analysis
    
    async def get_cost_optimization_recommendations(self, cost_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate cost optimization recommendations."""
        recommendations = []
        providers_data = cost_data['providers']
        
        for provider_name, provider_data in providers_data.items():
            services = provider_data['services']
            total_cost = provider_data['total_cost']
            
            # Identify high-cost services
            for service, cost in services.items():
                if cost > total_cost * 0.2:  # Service costs more than 20% of total
                    recommendations.append({
                        'provider': provider_name,
                        'service': service,
                        'cost': cost,
                        'recommendation': f"Review {service} usage and consider optimization",
                        'priority': 'high'
                    })
        
        return recommendations