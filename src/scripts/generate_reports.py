#!/usr/bin/env python3
"""Script to generate cost reports."""

import asyncio
import logging

from cloud_cost_monitoring.utils.config_loader import load_config
from cloud_cost_monitoring.core.cost_analyzer import CostAnalyzer
from cloud_cost_monitoring.core.report_generator import ReportGenerator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    """Main function."""
    try:
        config = load_config()
        cost_analyzer = CostAnalyzer(config)
        report_generator = ReportGenerator(config)
        
        logger.info("Generating reports...")
        cost_data = await cost_analyzer.collect_all_costs()
        
        # Generate reports
        daily_report = await report_generator.generate_daily_report(cost_data)
        weekly_report = await report_generator.generate_weekly_report(cost_data)
        monthly_report = await report_generator.generate_monthly_report(cost_data)
        
        logger.info(f"Daily report: ${daily_report.total_cost:.2f}")
        logger.info(f"Weekly report: ${weekly_report.total_cost:.2f}")
        logger.info(f"Monthly report: ${monthly_report.total_cost:.2f}")
        
    except Exception as e:
        logger.error(f"Error generating reports: {e}")
        raise

if __name__ == "__main__":
    asyncio.run(main())