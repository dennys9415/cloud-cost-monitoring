# Deployment Guide

## Deployment Options

### 1. Docker Compose (Recommended for Small to Medium Deployments)

#### Prerequisites
- Docker Engine 20.10+
- Docker Compose 2.0+

#### Deployment Steps

1. **Clone and configure**

```bash
git clone https://github.com/your-username/cloud-cost-monitoring.git
cd cloud-cost-monitoring
cp config/example.yaml config/production.yaml
cp .env.example .env
```

2. **Edit configuration**

Update config/production.yaml and .env with your settings.

3. **Deploy**

```bash
docker-compose up -d
```
4. **Verify**

```bash
docker-compose logs -f app
curl http://localhost:8000/health
```

## 2. Kubernetes

### Prerequisites

* Kubernetes cluster 1.20+
* Helm 3.0+

#### Using Helm

1. Create namespace

```bash
kubectl create namespace cloud-cost-monitoring
```

2. Create secrets

```bash
kubectl create secret generic cloud-cost-secrets \
  --namespace cloud-cost-monitoring \
  --from-literal=aws-access-key-id=your-key \
  --from-literal=aws-secret-access-key=your-secret
```

3. Deploy with Helm

```bash
helm install cloud-cost-monitoring ./charts/cloud-cost-monitoring \
  --namespace cloud-cost-monitoring
```

## 3. AWS ECS

### Prerequisites

* AWS CLI configured
* ECS cluster

### Deployment

1. Build and push Docker image

```bash
docker build -t your-registry/cloud-cost-monitoring:latest .
docker push your-registry/cloud-cost-monitoring:latest
```

2. Deploy ECS service

```bash
aws ecs create-service \
  --cluster your-cluster \
  --service-name cloud-cost-monitoring \
  --task-definition cloud-cost-task \
  --desired-count 1
```

## Production Considerations

### Security

1. Network Security

- Use VPC and security groups
- Restrict database access
- Use SSL/TLS for all connections

2. Secrets Management

- Use AWS Secrets Manager, Azure Key Vault, or HashiCorp Vault
- Never commit secrets to version control

3. API Security

- Implement authentication (JWT, OAuth2)
- Use rate limiting
- Enable CORS for specific origins

### Monitoring

1. Application Monitoring

- Use Prometheus and Grafana
- Monitor API response times
- Track error rates

2. Cost Monitoring

- Set up billing alerts in cloud providers
- Monitor the cost of the monitoring solution itself

3. Logging

- Use centralized logging (ELK stack, CloudWatch)
- Structured logging with JSON format
- Log retention policies

### Scaling

#### Horizontal Scaling

* Use load balancer for API
* Database connection pooling
* Redis for caching

#### Vertical Scaling

* Monitor resource usage
* Scale based on CPU and memory metrics

### Backup and Recovery

#### Database Backups

```bash
# PostgreSQL backup
pg_dump cloud_costs > backup.sql

# Automated backups with cron
0 2 * * * pg_dump -U user cloud_costs > /backups/cloud_costs_$(date +%Y%m%d).sql
```

#### Configuration Backups

* Version control for configuration
* Regular backups of database and logs

## Environment-Specific Configurations

### Development

* Debug mode enabled
* Local database
* Sample data generation

### Staging

* Mirrors production configuration
* Test data
* Performance testing

### Production

* Debug mode disabled
* Production database
* SSL/TLS enabled
* Monitoring and alerting

## Maintenance

### Regular Tasks

1. Database maintenance

```sql
-- Vacuum and analyze
VACUUM ANALYZE;
```

2. Log rotation

```bash
logrotate /etc/logrotate.d/cloud-cost-monitoring
```

3. Security updates

```bash
docker-compose pull
docker-compose up -d
```

### Updates

1. Backup current deployment
2. Update configuration
3. Deploy new version
4. Verify functionality
5. Rollback if issues

## Troubleshooting

### Common Issues

1. Database connection errors

- Check database URL
- Verify network connectivity
- Check database user permissions

2. Cloud provider authentication

- Verify credentials
- Check IAM roles and permissions
- Validate service principal configurations

3. High resource usage

- Check query performance
- Review indexing strategy
- Consider caching

See Troubleshooting for more details.