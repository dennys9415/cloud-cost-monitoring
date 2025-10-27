"""Integration tests for database."""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from cloud_cost_monitoring.database.models import Base, CostRecord

class TestDatabase:
    """Test cases for database operations."""
    
    @pytest.fixture
    def db_session(self):
        """Create a test database session."""
        engine = create_engine('sqlite:///:memory:')
        Base.metadata.create_all(engine)
        Session = sessionmaker(bind=engine)
        session = Session()
        yield session
        session.close()
    
    def test_create_cost_record(self, db_session):
        """Test creating a cost record."""
        cost_data = {
            'provider': 'aws',
            'service': 'EC2',
            'cost': 100.0,
            'currency': 'USD',
            'date': '2024-01-01T00:00:00'
        }
        
        record = CostRecord(**cost_data)
        db_session.add(record)
        db_session.commit()
        
        assert record.id is not None
        assert record.provider == 'aws'