from fastapi import APIRouter
from app.schemas.api import PortfolioAnalysisRequest, AnalyticsSummary
from app.schemas.portfolio import Portfolio
from app.services.pipeline_service import PipelineService
from app.analytics.engine import DeterministicAnalyticsEngine

router = APIRouter()
pipeline = PipelineService()
analytics_engine = DeterministicAnalyticsEngine()

@router.post("/analytics/portfolio", response_model=AnalyticsSummary)
async def analyze_portfolio_raw(req: PortfolioAnalysisRequest):
    portfolio = Portfolio(
        investor_profile=req.investor_profile,
        holdings=req.holdings
    )

    fund_map, warnings = await pipeline.resolve_portfolio_funds(portfolio.holdings)

    # Fetch NAV histories asynchronously
    nav_histories = {}
    for key, fund in fund_map.items():
        if fund and fund.scheme_id.isdigit():
            nav_histories[fund.scheme_id] = await pipeline.primary_provider.get_nav_history(fund.scheme_id)

    analytics = analytics_engine.run_analysis(portfolio, fund_map, nav_histories)
    return analytics
