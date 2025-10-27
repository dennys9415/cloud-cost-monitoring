# Cloud Cost Monitoring

A comprehensive solution for monitoring, analyzing, and optimizing cloud infrastructure costs across multiple cloud providers.

## Features

- **Multi-cloud Support**: AWS, Azure, and Google Cloud Platform
- **Cost Analysis**: Detailed cost breakdown and trend analysis
- **Alerting**: Real-time cost anomaly detection and budget alerts
- **Reporting**: Automated cost reports and optimization recommendations
- **REST API**: Full-featured API for integration and automation
- **Dashboard**: Web-based interface for cost visualization
- **Scheduled Tasks**: Automated cost collection and reporting

## Quick Start

### Prerequisites
- Python 3.9+
- Docker and Docker Compose
- Cloud provider credentials with appropriate permissions

### Installation

#### Using Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/your-username/cloud-cost-monitoring.git
cd cloud-cost-monitoring

# Setup environment
cp config/example.yaml config/production.yaml
cp .env.example .env

# Update configuration with your cloud credentials
edit config/production.yaml

# Start services
docker-compose up -d
```

#### Manual Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup database
createdb cloud_costs

# Run application
python -m cloud_cost_monitoring.main
```

### Configuration

#### 1. Configure Cloud Providers

Update config/production.yaml with your cloud credentials:

```yaml
cloud_providers:
  aws:
    enabled: true
    access_key_id: "${AWS_ACCESS_KEY_ID}"
    secret_access_key: "${AWS_SECRET_ACCESS_KEY}"
```

#### 2. Set Environment Variables

```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
```

#### 3. Access the Application

- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## Usage

### API Examples

```bash
# Get cost data for last 30 days
curl "http://localhost:8000/api/v1/costs?days=30"

# Get cost analysis
curl "http://localhost:8000/api/v1/costs/analysis"

# Get active alerts
curl "http://localhost:8000/api/v1/alerts"

# Generate weekly report
curl "http://localhost:8000/api/v1/reports/weekly"
```

### Command Line Tools

```bash
# Collect costs from all providers
python -m src.scripts.collect_costs

# Generate reports
python -m src.scripts.generate_reports

# Check for alerts
python -m src.scripts.check_alerts
```

## Documentation

* Getting Started
* Configuration Guide
* API Reference
* Deployment Guide
* Development Guide
* Troubleshooting

## Architecture

### Components

* API Layer: FastAPI-based REST API
* Core Engine: Cost analysis and alert management
* Provider Adapters: Cloud-specific cost data collection
* Database: PostgreSQL for data persistence
* Scheduler: Automated task execution

### Data Flow

1. Collect cost data from cloud providers
2. Store and analyze cost data
3. Generate alerts for anomalies and budget exceedances
4. Create reports and recommendations
5. Expose data via API and dashboard

## Supported Cloud Providers

### AWS

* Cost Explorer API integration
* Service-level cost breakdown
* Regional cost analysis

### Azure

* Cost Management API
* Subscription-level monitoring
* Resource group costing

### Google Cloud Platform

* Billing API integration
* Project-level cost tracking
* BigQuery export support

## Development

### Setup Development Environment

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Setup pre-commit hooks
pre-commit install

# Run tests
pytest

# Format code
black src/ tests/
```

## Project Structure

### Simple Structure

```text
src/cloud_cost_monitoring/
├── api/           # FastAPI application
├── core/          # Business logic
├── providers/     # Cloud provider implementations
├── database/      # Database models and operations
├── utils/         # Utility functions
└── scripts/       # Command-line scripts
```

### Entire Structure

```
cloud-cost-monitoring/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   ├── cd.yml
│   │   └── security-scan.yml
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.md
│       └── feature_request.md
├── src/
│   ├── cloud_cost_monitoring/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── providers/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   ├── aws/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── aws_provider.py
│   │   │   │   └── cost_explorer.py
│   │   │   ├── azure/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── azure_provider.py
│   │   │   │   └── cost_management.py
│   │   │   └── gcp/
│   │   │       ├── __init__.py
│   │   │       ├── gcp_provider.py
│   │   │       └── billing.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── cost_analyzer.py
│   │   │   ├── alert_manager.py
│   │   │   ├── report_generator.py
│   │   │   └── data_models.py
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── main.py
│   │   │   ├── routes.py
│   │   │   ├── middleware.py
│   │   │   └── models.py
│   │   ├── utils/
│   │   │   ├── __init__.py
│   │   │   ├── config_loader.py
│   │   │   ├── logger.py
│   │   │   └── helpers.py
│   │   └── database/
│   │       ├── __init__.py
│   │       ├── models.py
│   │       ├── crud.py
│   │       └── session.py
│   └── scripts/
│       ├── __init__.py
│       ├── collect_costs.py
│       ├── generate_reports.py
│       └── check_alerts.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_cost_analyzer.py
│   │   ├── test_alert_manager.py
│   │   └── test_providers.py
│   ├── integration/
│   │   ├── __init__.py
│   │   ├── test_api.py
│   │   └── test_database.py
│   └── fixtures/
│       ├── __init__.py
│       ├── sample_aws_data.json
│       └── sample_config.yaml
├── docs/
│   ├── getting-started.md
│   ├── configuration.md
│   ├── api-reference.md
│   ├── deployment.md
│   ├── development.md
│   └── troubleshooting.md
├── config/
│   ├── example.yaml
│   ├── alerts.yaml
│   └── __init__.py
├── scripts/
│   ├── deploy.sh
│   ├── setup.sh
│   ├── backup.sh
│   └── health_check.sh
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── setup.py
├── pyproject.toml
├── docker-compose.yml
├── Dockerfile
├── Makefile
├── .env.example
├── .pre-commit-config.yaml
├── alembic.ini
└── CHANGELOG.md
```

## Contributing

We welcome contributions! Please see our Contributing Guidelines for details.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

* Documentation: docs/
* Issues: GitHub Issues
* Discussions: GitHub Discussions

## Roadmap

* Real-time cost streaming
* Machine learning-based anomaly detection
* Cost optimization recommendations engine
* Multi-tenant support
* Advanced visualization dashboard
* Cost allocation tagging
* Forecasting and budgeting tools