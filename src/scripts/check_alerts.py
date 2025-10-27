#!/usr/bin/env python3
"""Script to check for cost alerts."""

import asyncio
import logging

from cloud_cost_monitoring.utils.config_loader import load_config
from cloud_cost_monitoring.core.cost_analyzer import CostAnalyzer
from cloud_cost_monitoring.core.alert_manager import AlertManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    """Main function."""
    try:
        config = load_config()
        cost_analyzer = CostAnalyzer(config)
        alert_manager = AlertManager(config)
        
        logger.info("Checking for alerts...")
        cost_data = await cost_analyzer.collect_all_costs()
        alerts = await alert_manager.check_budget_alerts(cost_data)
        
        if alerts:
            logger.info(f"Found {len(alerts)} alerts:")
            for alert in alerts:
                logger.info(f"  - {alert.message}")
            await alert_manager.send_alerts(alerts)
        else:
            logger.info("No alerts found.")
            
    except Exception as e:
        logger.error(f"Error checking alerts: {e}")
        raise

if __name__ == "__main__":
    asyncio.run(main())