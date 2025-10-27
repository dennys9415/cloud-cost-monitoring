# Getting Started with Cloud Cost Monitoring

## Overview

Cloud Cost Monitoring is a comprehensive solution for monitoring, analyzing, and optimizing cloud infrastructure costs across multiple cloud providers.

## Prerequisites

- Python 3.9 or higher
- Docker and Docker Compose
- Cloud provider accounts (AWS, Azure, GCP)
- Cloud provider credentials with appropriate permissions

## Quick Installation

### Using Docker (Recommended)

1. **Clone the repository**

```bash
git clone https://github.com/your-username/cloud-cost-monitoring.git
cd cloud-cost-monitoring
```

2. Configure environment

```bash
cp config/example.yaml config/production.yaml
cp .env.example .env
```

3. Update configuration

Edit config/production.yaml with your cloud credentials and settings.

4. Start services

```bash
docker-compose up -d
```

5. Verify installation

```bash
curl http://localhost:8000/health
```

## Manual Installation

1. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Setup database

```bash
# Install PostgreSQL and create database
createdb cloud_costs
```

4. Run application

```bash
python -m cloud_cost_monitoring.main
```

## Configuration

### Cloud Provider Setup

#### AWS

1. Create an IAM user with Cost Explorer permissions
2. Set environment variables:

```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
```

### Azure

1. Create a Service Principal with Cost Management Reader role
2. Set environment variables:

```bash
export AZURE_TENANT_ID=your_tenant_id
export AZURE_CLIENT_ID=your_client_id
export AZURE_CLIENT_SECRET=your_client_secret
export AZURE_SUBSCRIPTION_ID=your_subscription_id
```

### GCP

1. Create a Service Account with Billing Viewer role
2. Download credentials JSON file
3. Set environment variable:

```bash
export GCP_CREDENTIALS_FILE=path/to/credentials.json
```

## Usage

### Web Dashboard

Access the web interface at http://localhost:3000 (if frontend is deployed).

### API Usage

The REST API is available at http://localhost:8000.

```bash
# Get current costs
curl http://localhost:8000/api/v1/costs?days=30

# Get cost analysis
curl http://localhost:8000/api/v1/costs/analysis

# Get alerts
curl http://localhost:8000/api/v1/alerts
```

### Command Line

```bash
# Collect costs
python -m src.scripts.collect_costs

# Generate reports
python -m src.scripts.generate_reports

# Check alerts
python -m src.scripts.check_alerts
```

## Next Steps

* Configuration Guide
* API Reference
* Deployment Guide
* Troubleshooting