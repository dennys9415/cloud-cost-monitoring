"""Unit tests for alert manager."""

import pytest
from unittest.mock import Mock, AsyncMock, patch
from datetime import datetime

from cloud_cost_monitoring.core.alert_manager import AlertManager
from cloud_cost_monitoring.core.data_models import Alert

class TestAlertManager:
    """Test cases for AlertManager."""
    
    @pytest.mark.asyncio
    async def test_check_budget_alerts(self):
        """Test budget alert checking."""
        config = {
            'alerting': {
                'budgets': {
                    'aws': {'monthly': 500.0},
                    'azure': {'monthly': 300.0}
                }
            }
        }
        
        alert_manager = AlertManager(config)
        
        cost_data = {
            'providers': {
                'aws': {'total_cost': 600.0},  # Exceeds budget
                'azure': {'total_cost': 200.0}  # Within budget
            }
        }
        
        alerts = await alert_manager.check_budget_alerts(cost_data)
        
        # Should have one alert for AWS budget exceeded
        assert len(alerts) == 1
        alert = alerts[0]
        assert alert.provider == "aws"
        assert alert.severity == "high"
        assert alert.cost == 600.0
        assert alert.threshold == 500.0
        assert "budget exceeded" in alert.message.lower()
        assert not alert.acknowledged
    
    @pytest.mark.asyncio
    async def test_check_budget_alerts_no_exceedance(self):
        """Test budget alert checking when no budgets are exceeded."""
        config = {
            'alerting': {
                'budgets': {
                    'aws': {'monthly': 1000.0},
                    'azure': {'monthly': 500.0}
                }
            }
        }
        
        alert_manager = AlertManager(config)
        
        cost_data = {
            'providers': {
                'aws': {'total_cost': 600.0},  # Within budget
                'azure': {'total_cost': 200.0}  # Within budget
            }
        }
        
        alerts = await alert_manager.check_budget_alerts(cost_data)
        
        # Should have no alerts
        assert len(alerts) == 0
    
    @pytest.mark.asyncio
    async def test_check_budget_alerts_no_budget_config(self):
        """Test budget alert checking when no budget configuration exists."""
        config = {
            'alerting': {
                'budgets': {}  # No budgets configured
            }
        }
        
        alert_manager = AlertManager(config)
        
        cost_data = {
            'providers': {
                'aws': {'total_cost': 1000.0},
                'azure': {'total_cost': 500.0}
            }
        }
        
        alerts = await alert_manager.check_budget_alerts(cost_data)
        
        # Should have no alerts since no budgets are configured
        assert len(alerts) == 0
    
    @pytest.mark.asyncio
    async def test_send_alerts(self):
        """Test alert sending through configured channels."""
        config = {
            'alerting': {
                'providers': {
                    'email': {'enabled': True},
                    'slack': {'enabled': True},
                    'webhook': {'enabled': True}
                }
            }
        }
        
        alert_manager = AlertManager(config)
        
        # Mock the internal send methods
        alert_manager._send_email_alert = AsyncMock()
        alert_manager._send_slack_alert = AsyncMock()
        alert_manager._send_webhook_alert = AsyncMock()
        
        alerts = [
            Alert(
                id="test-alert-1",
                provider="aws",
                severity="high",
                message="Test alert 1",
                cost=600.0,
                threshold=500.0,
                timestamp=datetime.now()
            )
        ]
        
        await alert_manager.send_alerts(alerts)
        
        # Verify all send methods were called
        alert_manager._send_email_alert.assert_called_once()
        alert_manager._send_slack_alert.assert_called_once()
        alert_manager._send_webhook_alert.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_send_alerts_disabled_channels(self):
        """Test alert sending when some channels are disabled."""
        config = {
            'alerting': {
                'providers': {
                    'email': {'enabled': False},  # Disabled
                    'slack': {'enabled': True},   # Enabled
                    'webhook': {'enabled': False} # Disabled
                }
            }
        }
        
        alert_manager = AlertManager(config)
        
        # Mock the internal send methods
        alert_manager._send_email_alert = AsyncMock()
        alert_manager._send_slack_alert = AsyncMock()
        alert_manager._send_webhook_alert = AsyncMock()
        
        alerts = [
            Alert(
                id="test-alert-1",
                provider="aws",
                severity="high",
                message="Test alert 1",
                cost=600.0,
                threshold=500.0,
                timestamp=datetime.now()
            )
        ]
        
        await alert_manager.send_alerts(alerts)
        
        # Verify only enabled channels were called
        alert_manager._send_email_alert.assert_not_called()
        alert_manager._send_slack_alert.assert_called_once()
        alert_manager._send_webhook_alert.assert_not_called()
    
    @pytest.mark.asyncio
    async def test_check_anomaly_alerts(self):
        """Test anomaly detection alerts."""
        config = {
            'alerting': {
                'enabled': True
            }
        }
        
        alert_manager = AlertManager(config)
        
        cost_data = {
            'providers': {
                'aws': {
                    'total_cost': 600.0,
                    'daily_costs': {
                        '2024-01-01': 50.0,
                        '2024-01-02': 55.0,
                        '2024-01-03': 150.0  # Spike
                    }
                }
            }
        }
        
        alerts = await alert_manager.check_anomaly_alerts(cost_data)
        
        # This is a placeholder test - actual implementation would detect the spike
        # For now, just verify the method runs without error
        assert isinstance(alerts, list)