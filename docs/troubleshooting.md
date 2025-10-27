# Troubleshooting Guide

## Common Issues and Solutions

### Database Connection Issues

#### Error: "Connection refused"

**Symptoms:**
- Application fails to start
- Database connection errors in logs

**Solutions:**

1. Check if PostgreSQL is running:

```bash
sudo systemctl status postgresql
```

2. Verify connection string:

```yaml
database:
  url: "postgresql://username:password@localhost:5432/cloud_costs"
```

3. Check database exists:

```bash
psql -h localhost -U username -l
```

4. Verify user permissions:

```sql
GRANT ALL PRIVILEGES ON DATABASE cloud_costs TO username;
```

#### Error: "Too many connections"

#### Solutions:

1. Increase connection pool size:

```yaml
database:
  pool_size: 20
  max_overflow: 30
```

2. Check for connection leaks in code
3. Monitor database connections

## Cloud Provider Authentication

### AWS Credentials Issues

#### Error: "InvalidClientTokenId"

#### Solutions:

1. Verify AWS credentials:

```bash
aws sts get-caller-identity
```

2. Check IAM permissions:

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

3. Verify region configuration

### Azure Authentication Issues

#### Error: "InvalidAuthenticationToken"

#### Solutions:

1. Check service principal configuration:

```bash
az ad sp list --display-name your-sp-name
```

2. Verify subscription access:

```bash
az role assignment list --assignee your-client-id
```

3. Check environment variables:

```bash
echo $AZURE_TENANT_ID
echo $AZURE_CLIENT_ID
echo $AZURE_CLIENT_SECRET
echo $AZURE_SUBSCRIPTION_ID
```

### GCP Authentication Issues

#### Error: "Permission denied"

#### Solutions:

1. Verify service account exists:

```bash
gcloud iam service-accounts list
```

2. Check billing account access:

```bash
gcloud billing accounts list
```

3. Validate credentials file:

```bash
cat $GCP_CREDENTIALS_FILE
```

## Performance Issues

#### Slow Cost Collection

#### Symptoms:

* Cost collection takes more than 5 minutes
* High CPU usage during collection

#### Solutions:

1. Enable provider-specific optimizations:

```yaml
aws:
  use_cache: true
  cache_ttl: 3600
```

2. Reduce date range for initial testing
3. Use async operations properly
4. Check network latency to cloud providers

### High Memory Usage

#### Solutions:

1. Implement data pagination
2. Use generators for large datasets
3. Monitor memory usage:

```bash
docker stats container_name
```

4. Adjust Python garbage collection

## API Issues

### CORS Errors

#### Error: "Access to fetch blocked by CORS policy"

#### Solutions:

1. Update CORS configuration:

```yaml
api:
  cors_origins:
    - "http://localhost:3000"
    - "https://your-domain.com"
```

2. Verify frontend URL is in allowed origins

3. Check API middleware configuration

### Rate Limiting

#### Solutions:

1. Implement request throttling
2. Use caching for frequent requests
3. Monitor API usage patterns

## Alerting Issues

### Alerts Not Triggering

#### Symptoms:

* Cost exceeds threshold but no alerts

#### Solutions:

1. Check alert configuration:

```yaml
alerting:
  enabled: true
  budgets:
    aws:
      monthly: 1000.0
```

2. Verify alert manager is running
3. Check notification channel configurations
4. Review application logs for alert errors

### Duplicate Alerts

#### Solutions:

1. Implement alert deduplication
2. Use alert cooldown periods
3. Check alert scheduling configuration

### Logging and Debugging

#### Enable Debug Logging

```yaml
app:
  debug: true
  log_level: "DEBUG"
```

#### Check Application Logs

```bash
# Docker
docker-compose logs -f app

# Systemd
journalctl -u cloud-cost-monitoring -f

# File logs
tail -f cloud_cost_monitoring.log
```

#### Common Log Patterns

#### Error: "Provider connection timeout"

* Check network connectivity
* Verify provider endpoints
* Adjust timeout settings

#### Error: "Data parsing failed"

* Check API response format
* Update data parsing logic
* Handle provider API changes

## Deployment Issues

### Docker Container Fails to Start

#### Solutions:

1. Check container logs:

```bash
docker logs container_name
```

2. Verify environment variables:

```bash
docker exec container_name env
```

3. Check resource limits:

```yaml
services:
  app:
    deploy:
      resources:
        limits:
          memory: 1G
```

### Kubernetes Pod Issues

#### Solutions:

1. Check pod status:

```bash
kubectl get pods -n cloud-cost-monitoring
```

2. View pod logs:

```bash
kubectl logs -f deployment/cloud-cost-monitoring
```

3. Check resource requests:

```yaml
resources:
  requests:
    memory: "512Mi"
    cpu: "500m"
  limits:
    memory: "1Gi"
    cpu: "1000m"
```

## Monitoring and Metrics

### Key Metrics to Monitor

1. Application Health

- API response time
- Error rate
- Memory usage

2. Cost Collection

- Collection duration
- Provider success rate
- Data freshness

3. Database

- Connection pool usage
- Query performance
- Storage usage

## Setting Up Alerts

```yaml
# Example Prometheus alerts
- alert: HighErrorRate
  expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.1
  for: 5m
  labels:
    severity: critical
  annotations:
    summary: "High error rate detected"
```

## Recovery Procedures

### Database Recovery

1. From backup:

```bash
psql -h localhost -U username cloud_costs < backup.sql
```

2. Recreate database:

```bash
dropdb cloud_costs
createdb cloud_costs
alembic upgrade head
```

### Application Recovery

1. Restart services:

```bash
docker-compose restart
```

2. Scale deployment:

```bash
kubectl scale deployment/cloud-cost-monitoring --replicas=3
```

3. Rollback deployment:

```bash
kubectl rollout undo deployment/cloud-cost-monitoring
```

## Getting Help

### Community Support

* GitHub Issues: https://github.com/your-username/cloud-cost-monitoring/issues
* Documentation: https://github.com/your-username/cloud-cost-monitoring/docs

### Debug Information

When reporting issues, include:

1. Application version:

```bash
python -c "import cloud_cost_monitoring; print(cloud_cost_monitoring.__version__)"
```

2. Configuration (sanitized):

```bash
cat config/production.yaml | grep -v password
```

3. Log excerpts:

```bash
tail -100 cloud_cost_monitoring.log
```

4. Environment information:

```bash
python --version
docker --version
kubectl version
```