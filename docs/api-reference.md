# API Reference

## Base URL

http://localhost:8000/api/v1

## Authentication

Currently, the API does not require authentication for local development. For production use, implement authentication middleware.

## Endpoints

### Costs

#### Get Cost Data

GET /costs


**Parameters:**

- `days` (integer, optional): Number of days of cost data to retrieve. Default: 30

**Response:**

```json
{
  "total_cost": 1500.0,
  "providers": {
    "aws": {
      "total_cost": 1000.0,
      "services": {
        "EC2": 600.0,
        "S3": 400.0
      },
      "daily_costs": {
        "2024-01-01": 50.0,
        "2024-01-02": 55.0
      }
    }
  },
  "period": {
    "start": "2024-01-01T00:00:00",
    "end": "2024-01-31T23:59:59"
  }
}
```

### Get Cost Analysis

* GET /costs/analysis

**Parameters:**

- days (integer, optional): Number of days to analyze. Default: 30

**Response:**

``` json
{
  "total_cost": 1500.0,
  "service_breakdown": {
    "aws": {
      "top_service": "EC2",
      "top_service_cost": 600.0,
      "total": 1000.0
    }
  },
  "daily_averages": {
    "aws": 33.33
  },
  "peak_costs": {
    "aws": 55.0
  }
}
```

## Alerts

### Get Alerts

* GET /alerts

**Parameters:**

- acknowledged (boolean, optional): Filter by acknowledged status
- severity (string, optional): Filter by severity (low, medium, high, critical)

**Response:**

```json
[
  {
    "id": "alert_123",
    "provider": "aws",
    "severity": "high",
    "message": "Budget exceeded",
    "cost": 1100.0,
    "threshold": 1000.0,
    "timestamp": "2024-01-01T12:00:00",
    "acknowledged": false
  }
]
```

### Acknowledge Alert

* POST /alerts/{alert_id}/acknowledge

## Reports

### Generate Daily Report

* GET /reports/daily

### Generate Weekly Report

* GET /reports/weekly

### Generate Monthly Report

* GET /reports/monthly

**Response:**

```json
{
  "id": "daily_20240101",
  "period_start": "2024-01-01T00:00:00",
  "period_end": "2024-01-02T00:00:00",
  "total_cost": 1500.0,
  "provider_breakdown": {
    "aws": 1000.0,
    "azure": 500.0
  },
  "recommendations": [
    {
      "provider": "aws",
      "service": "EC2",
      "cost": 600.0,
      "recommendation": "Consider using reserved instances",
      "priority": "medium"
    }
  ],
  "generated_at": "2024-01-02T06:00:00"
}
```

## Providers

### Get Configured Providers

* GET /providers

**Response:**

```json
[
  {
    "name": "aws",
    "enabled": true
  },
  {
    "name": "azure",
    "enabled": false
  }
]
```

## Recommendations

### Get Optimization Recommendations

* GET /recommendations

**Response:**

```json
[
  {
    "provider": "aws",
    "service": "EC2",
    "cost": 600.0,
    "recommendation": "Review EC2 instance types and consider downsizing",
    "priority": "high"
  }
]
```

## Error Handling

### Common HTTP Status Codes

* 200 OK: Request successful
* 400 Bad Request: Invalid parameters
* 404 Not Found: Resource not found
* 500 Internal Server Error: Server error

### Error Response Format

```json
{
  "error": "Error message describing what went wrong"
}
```

## Examples

### Using curl

```bash
# Get 30 days of cost data
curl "http://localhost:8000/api/v1/costs?days=30"

# Get high severity alerts
curl "http://localhost:8000/api/v1/alerts?severity=high"

# Acknowledge an alert
curl -X POST "http://localhost:8000/api/v1/alerts/alert_123/acknowledge"
```

### Using Python

```python
import requests

base_url = "http://localhost:8000/api/v1"

# Get cost data
response = requests.get(f"{base_url}/costs?days=30")
cost_data = response.json()

# Get recommendations
response = requests.get(f"{base_url}/recommendations")
recommendations = response.json()
```