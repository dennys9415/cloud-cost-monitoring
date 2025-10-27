#!/usr/bin/env python3
"""Script to collect costs from all cloud providers."""

import asyncio
import logging
from datetime import datetime

from cloud_cost_monitoring.utils.config_loader import load_config
from cloud_cost_monitoring.core.cost_analyzer import CostAnalyzer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    """Main function."""
    try:
        config = load_config()
        cost_analyzer = CostAnalyzer(config)
        
        logger.info("Starting cost collection...")
        cost_data = await cost_analyzer.collect_all_costs()
        
        logger.info(f"Cost collection completed. Total cost: ${cost_data['total_cost']:.2f}")
        
        # Print summary
        for provider, data in cost_data['providers'].items():
            logger.info(f"{provider}: ${data['total_cost']:.2f}")
            
    except Exception as e:
        logger.error(f"Error collecting costs: {e}")
        raise

if __name__ == "__main__":
    asyncio.run(main())