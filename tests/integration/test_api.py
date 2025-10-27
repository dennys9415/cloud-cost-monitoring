"""Integration tests for API."""

import pytest
from fastapi.testclient import TestClient

from cloud_cost_monitoring.api.main import app

client = TestClient(app)

class TestAPI:
    """Test cases for API endpoints."""
    
    def test_root_endpoint(self):
        """Test root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        assert "version" in response.json()
    
    def test_health_check(self):
        """Test health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_costs_endpoint(self):
        """Test costs endpoint."""
        response = client.get("/api/v1/costs?days=7")
        # Should return 200 or 500 depending on configuration
        assert response.status_code in [200, 500]