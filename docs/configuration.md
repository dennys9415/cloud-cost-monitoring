# Configuration Guide

## Configuration Files

The application uses YAML configuration files located in the `config/` directory.

### Main Configuration (`config/production.yaml`)

#### Application Settings
```yaml
app:
  name: "cloud-cost-monitoring"
  environment: "production"
  debug: false
  log_level: "INFO"
```

### Database Configuration

```yaml
database:
  url: "postgresql://user:password@localhost:5432/cloud_costs"
  pool_size: 10
  max_overflow: 20
```

### Cloud Providers

Configure each cloud provider you want to monitor:

```yaml
cloud_providers:
  aws:
    enabled: true
    access_key_id: "${AWS_ACCESS_KEY_ID}"
    secret_access_key: "${AWS_SECRET_ACCESS_KEY}"
    regions:
      - "us-east-1"
      - "us-west-2"
```

### Alerting

Configure alert thresholds and notification channels:

```yaml
alerting:
  enabled: true
  budgets:
    aws:
      monthly: 1000.0
  providers:
    email:
      enabled: true
      smtp_server: "smtp.gmail.com"
      smtp_port: 587
```

### Scheduling

Configure automated task schedules:

```yaml
scheduling:
  cost_collection: "0 2 * * *"  # Daily at 2 AM
  report_generation: "0 6 * * 1"  # Weekly on Monday at 6 AM
```

### Alert Configuration (config/alerts.yaml)

Define custom alert rules:

```yaml
budget_alerts:
  - name: "monthly_budget_exceeded"
    type: "budget"
    threshold:
      absolute: 1000.0
    severity: "high"
```

### Environment Variables

Use environment variables for sensitive configuration:

```bash
# AWS
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key

# Azure
export AZURE_TENANT_ID=your_tenant_id
export AZURE_CLIENT_ID=your_client_id
export AZURE_CLIENT_SECRET=your_client_secret

# Database
export DATABASE_URL=postgresql://user:password@host:5432/dbname
```

## Required Permissions

### AWS IAM Policy

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ce:GetCostAndUsage",
                "ce:GetCostForecast"
            ],
            "Resource": "*"
        }
    ]
}
```

### Azure RBAC

* Cost Management Reader role on subscription

### GCP IAM

* Billing Account Viewer role
* BigQuery Job User (if using BigQuery exports)

## Validation

Test your configuration:

```bash
# Validate configuration
python -c "from cloud_cost_monitoring.utils.config_loader import load_config; load_config()"

# Test cloud provider connections
python -m src.scripts.collect_costs
```

See Troubleshooting for common configuration issues.