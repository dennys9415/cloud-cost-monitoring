"""Pytest configuration and fixtures."""

import pytest
import asyncio
import json
import yaml
from pathlib import Path
from typing import Dict, Any

from cloud_cost_monitoring.utils.config_loader import load_config

@pytest.fixture
def sample_config() -> Dict[str, Any]:
    """Load sample configuration from fixtures."""
    config_path = Path(__file__).parent / "fixtures" / "sample_config.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

@pytest.fixture
def sample_aws_data() -> Dict[str, Any]:
    """Load sample AWS data from fixtures."""
    data_path = Path(__file__).parent / "fixtures" / "sample_aws_data.json"
    with open(data_path, 'r') as f:
        return json.load(f)

@pytest.fixture
def sample_cost_data() -> Dict[str, Any]:
    """Sample cost data for testing."""
    return {
        'total_cost': 1000.0,
        'providers': {
            'aws': {
                'total_cost': 600.0,
                'services': {
                    'EC2': 400.0,
                    'S3': 200.0
                },
                'daily_costs': {
                    '2024-01-01': 20.0,
                    '2024-01-02': 25.0
                }
            },
            'azure': {
                'total_cost': 400.0,
                'services': {
                    'Virtual Machines': 300.0,
                    'Storage': 100.0
                },
                'daily_costs': {
                    '2024-01-01': 15.0,
                    '2024-01-02': 18.0
                }
            }
        }
    }

@pytest.fixture(scope="session")
def event_loop():
    """Create event loop for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture
def mock_aws_config():
    """Mock AWS configuration for testing."""
    return {
        'enabled': True,
        'access_key_id': 'test-key',
        'secret_access_key': 'test-secret',
        'regions': ['us-east-1']
    }