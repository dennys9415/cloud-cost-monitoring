"""API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from datetime import datetime, timedelta

from ..core.cost_analyzer import CostAnalyzer
from ..core.alert_manager import AlertManager
from ..core.report_generator import ReportGenerator
from ..core.data_models import CostAnalysis, Alert, Report
from ..utils.config_loader import get_config

router = APIRouter()

# Dependency injection
def get_cost_analyzer():
    config = get_config()
    return CostAnalyzer(config)

def get_alert_manager():
    config = get_config()
    return AlertManager(config)

def get_report_generator():
    config = get_config()
    return ReportGenerator(config)

@router.get("/costs")
async def get_costs(
    days: int = Query(30, ge=1, le=365),
    cost_analyzer: CostAnalyzer = Depends(get_cost_analyzer)
):
    """Get cost data for the specified number of days."""
    try:
        cost_data = await cost_analyzer.collect_all_costs()
        return cost_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/costs/analysis")
async def get_cost_analysis(
    days: int = Query(30, ge=1, le=365),
    cost_analyzer: CostAnalyzer = Depends(get_cost_analyzer)
):
    """Get cost analysis for the specified period."""
    try:
        cost_data = await cost_analyzer.collect_all_costs()
        analysis = await cost_analyzer.analyze_cost_trends(cost_data)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/alerts")
async def get_alerts(
    acknowledged: Optional[bool] = None,
    severity: Optional[str] = None,
    alert_manager: AlertManager = Depends(get_alert_manager)
):
    """Get cost alerts."""
    try:
        alerts = await alert_manager.check_all_alerts()
        
        # Filter alerts
        if acknowledged is not None:
            alerts = [alert for alert in alerts if alert.acknowledged == acknowledged]
        if severity:
            alerts = [alert for alert in alerts if alert.severity == severity]
        
        return alerts
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/alerts/{alert_id}/acknowledge")
async def acknowledge_alert(
    alert_id: str,
    alert_manager: AlertManager = Depends(get_alert_manager)
):
    """Acknowledge an alert."""
    try:
        # Implementation would update alert status in database
        return {"message": f"Alert {alert_id} acknowledged"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reports/daily")
async def get_daily_report(
    report_generator: ReportGenerator = Depends(get_report_generator),
    cost_analyzer: CostAnalyzer = Depends(get_cost_analyzer)
):
    """Generate daily cost report."""
    try:
        cost_data = await cost_analyzer.collect_all_costs()
        report = await report_generator.generate_daily_report(cost_data)
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reports/weekly")
async def get_weekly_report(
    report_generator: ReportGenerator = Depends(get_report_generator),
    cost_analyzer: CostAnalyzer = Depends(get_cost_analyzer)
):
    """Generate weekly cost report."""
    try:
        cost_data = await cost_analyzer.collect_all_costs()
        report = await report_generator.generate_weekly_report(cost_data)
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reports/monthly")
async def get_monthly_report(
    report_generator: ReportGenerator = Depends(get_report_generator),
    cost_analyzer: CostAnalyzer = Depends(get_cost_analyzer)
):
    """Generate monthly cost report."""
    try:
        cost_data = await cost_analyzer.collect_all_costs()
        report = await report_generator.generate_monthly_report(cost_data)
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/providers")
async def get_providers(cost_analyzer: CostAnalyzer = Depends(get_cost_analyzer)):
    """Get configured cloud providers."""
    providers = []
    for provider in cost_analyzer.providers:
        providers.append({
            'name': provider.name,
            'enabled': True
        })
    return providers

@router.get("/recommendations")
async def get_recommendations(
    cost_analyzer: CostAnalyzer = Depends(get_cost_analyzer)
):
    """Get cost optimization recommendations."""
    try:
        cost_data = await cost_analyzer.collect_all_costs()
        recommendations = await cost_analyzer.get_cost_optimization_recommendations(cost_data)
        return recommendations
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))