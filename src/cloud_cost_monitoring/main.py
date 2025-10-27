"""Main application entry point."""

import asyncio
import logging
from typing import Dict, Any

from .utils.config_loader import load_config
from .utils.logger import setup_logging
from .core.cost_analyzer import CostAnalyzer
from .core.alert_manager import AlertManager
from .database.session import init_db

logger = logging.getLogger(__name__)

class CloudCostMonitor:
    """Main class for cloud cost monitoring application."""
    
    def __init__(self, config_path: str = "config/production.yaml"):
        self.config = load_config(config_path)
        self.cost_analyzer = None
        self.alert_manager = None
        
    async def initialize(self):
        """Initialize the application."""
        setup_logging(self.config.get('app', {}).get('log_level', 'INFO'))
        logger.info("Initializing Cloud Cost Monitor")
        
        # Initialize database
        await init_db(self.config['database']['url'])
        
        # Initialize core components
        self.cost_analyzer = CostAnalyzer(self.config)
        self.alert_manager = AlertManager(self.config)
        
        logger.info("Cloud Cost Monitor initialized successfully")
    
    async def collect_costs(self) -> Dict[str, Any]:
        """Collect costs from all configured cloud providers."""
        if not self.cost_analyzer:
            raise RuntimeError("Cost analyzer not initialized")
        
        return await self.cost_analyzer.collect_all_costs()
    
    async def check_alerts(self):
        """Check for cost alerts."""
        if not self.alert_manager:
            raise RuntimeError("Alert manager not initialized")
        
        return await self.alert_manager.check_all_alerts()
    
    async def run(self):
        """Run the main application loop."""
        await self.initialize()
        
        while True:
            try:
                # Collect costs
                costs = await self.collect_costs()
                
                # Check alerts
                alerts = await self.check_alerts()
                
                # Wait for next collection cycle
                await asyncio.sleep(3600)  # 1 hour
                
            except Exception as e:
                logger.error(f"Error in main loop: {e}")
                await asyncio.sleep(300)  # Wait 5 minutes before retry

async def main():
    """Main function."""
    monitor = CloudCostMonitor()
    await monitor.run()

if __name__ == "__main__":
    asyncio.run(main())