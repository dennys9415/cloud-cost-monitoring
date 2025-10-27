"""Logging configuration."""

import logging
import sys
from typing import Dict, Any

def setup_logging(level: str = "INFO", config: Dict[str, Any] = None):
    """Setup logging configuration."""
    log_level = getattr(logging, level.upper(), logging.INFO)
    
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('cloud_cost_monitoring.log')
        ]
    )
    
    # Set specific log levels for noisy libraries
    logging.getLogger('azure').setLevel(logging.WARNING)
    logging.getLogger('boto3').setLevel(logging.WARNING)
    logging.getLogger('botocore').setLevel(logging.WARNING)
    logging.getLogger('urllib3').setLevel(logging.WARNING)