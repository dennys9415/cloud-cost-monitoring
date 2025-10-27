# Development Guide

## Development Environment Setup

### Prerequisites

- Python 3.9+
- PostgreSQL 13+
- Redis 6+

### Local Setup

1. **Clone repository**

```bash
git clone https://github.com/your-username/cloud-cost-monitoring.git
cd cloud-cost-monitoring
```

2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows
```

3. Install dependencies

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development dependencies
```

4. Setup pre-commit hooks

```bash
pre-commit install
```

5. Database setup

```bash
createdb cloud_costs_dev
```

6. Configuration

```bash
cp config/example.yaml config/development.yaml
# Edit config/development.yaml with local settings
```

## Running the Application

### Development Server

```bash
uvicorn cloud_cost_monitoring.api.main:app --reload --host 0.0.0.0 --port 8000
```

### Background Worker

```bash
python -m cloud_cost_monitoring.main
```

### Using Docker Compose

```bash
docker-compose -f docker-compose.dev.yml up --build
```

## Project Structure

```text
src/cloud_cost_monitoring/
├── api/                 # FastAPI application
├── core/               # Business logic
├── providers/          # Cloud provider implementations
├── database/           # Database models and operations
├── utils/              # Utility functions
└── scripts/            # Command-line scripts
```

## Code Style

We use several tools to maintain code quality:

### Formatting

```bash
black src/ tests/
```

### Linting

```bash
flake8 src/ tests/
```

### Type Checking

```bash
mypy src/
```

### Import Sorting

```bash
isort src/ tests/
```

## Testing

### Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=src --cov-report=html

# Specific test file
pytest tests/unit/test_cost_analyzer.py

# With specific marker
pytest -m "not slow"
```

### Test Structure

* tests/unit/: Unit tests for individual components
* tests/integration/: Integration tests
* tests/fixtures/: Test data and fixtures

### Writing Tests

```python
import pytest
from unittest.mock import Mock, AsyncMock

class TestCostAnalyzer:
    @pytest.mark.asyncio
    async def test_cost_collection(self):
        # Arrange
        mock_provider = Mock()
        mock_provider.get_costs = AsyncMock(return_value=[])
        
        # Act
        result = await cost_analyzer.collect_costs()
        
        # Assert
        assert 'total_cost' in result
```

### Adding New Cloud Providers

1. Create provider package

```text
src/cloud_cost_monitoring/providers/new_provider/
├── __init__.py
├── new_provider.py
└── cost_client.py
```

2. Implement base interface

```python
from ..base import CloudProvider

class NewProvider(CloudProvider):
    async def get_costs(self, start_date, end_date):
        # Implementation
        pass
```

3. Update configuration

Add provider configuration to config/example.yaml

4. Add tests

Create tests in tests/unit/test_new_provider.py

## Database Migrations

We use Alembic for database migrations:

### Create Migration

```bash
alembic revision --autogenerate -m "Add new table"
```

### Apply Migration

```bash
alembic upgrade head
```
### Rollback Migration

```bash
alembic downgrade -1
```

## API Development

### Adding New Endpoints

1. Create route in api/routes.py

```python
@router.get("/new-endpoint")
async def new_endpoint():
    return {"message": "Hello World"}
```

2. Add request/response models in api/models.py

```python
class NewEndpointResponse(BaseModel):
    message: str
```

3. Update tests in tests/integration/test_api.py

## API Documentation

The API is automatically documented using Swagger UI:

* http://localhost:8000/docs
* http://localhost:8000/redoc

## Debugging

### Logging

```python
import logging

logger = logging.getLogger(__name__)
logger.info("Processing costs")
logger.error("Error occurred", exc_info=True)
```

### Debug Mode

Set app.debug: true in configuration to enable detailed error messages.

## VS Code Configuration

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: FastAPI",
            "type": "python",
            "request": "launch",
            "module": "uvicorn",
            "args": ["cloud_cost_monitoring.api.main:app", "--reload"],
            "jinja": true
        }
    ]
}
```

## Contributing

### Branch Strategy

* main: Production-ready code
* develop: Development branch
* feature/: Feature branches
* hotfix/: Hotfix branches

### Pull Request Process

1. Create feature branch from develop
2. Make changes and add tests
3. Ensure all tests pass
4. Update documentation
5. Create pull request
6. Code review and merge

### Commit Message Convention

```text
feat: add new cost analyzer
fix: resolve database connection issue
docs: update API documentation
style: format code with black
refactor: reorganize provider classes
test: add unit tests for AWS provider
chore: update dependencies
```

## Performance Optimization

### Database Optimization

* Use appropriate indexes
* Monitor slow queries
* Use connection pooling

### Caching

* Use Redis for frequent queries
* Cache provider responses
* Implement cache invalidation

### Async Operations

* Use async/await for I/O operations
* Avoid blocking calls
* Use connection pooling

## Security Considerations

### Input Validation

* Use Pydantic models for API validation
* Sanitize user inputs
* Validate cloud provider responses

### Secret Management

* Never hardcode secrets
* Use environment variables
* Rotate credentials regularly

### Dependency Security

* Regularly update dependencies
* Use security scanning tools
* Monitor for vulnerabilities