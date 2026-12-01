import uuid
from fastapi import APIRouter, HTTPException
from app.schemas.api import PortfolioAnalysisRequest, PortfolioAnalysisResponse, PortfolioSummary
from app.schemas.portfolio import Portfolio
from app.services.pipeline_service import PipelineService
from app.analytics.engine import DeterministicAnalyticsEngine
from app.evidence.engine import EvidenceEngine
from app.llm.engine import LLMEngine
from app.core.logging import logger

router = APIRouter()
pipeline = PipelineService()
analytics_engine = DeterministicAnalyticsEngine()
evidence_engine = EvidenceEngine()
llm_engine = LLMEngine()

@router.post("/portfolio/analyze", response_model=PortfolioAnalysisResponse)
async def analyze_portfolio(req: PortfolioAnalysisRequest):
    req_id = f"req_{uuid.uuid4().hex[:8]}"
    logger.info(f"[{req_id}] Starting portfolio analysis for investor {req.investor_profile.investor_id}")

    try:
        # 1. Parse into Pydantic model
        portfolio = Portfolio(
            investor_profile=req.investor_profile,
            holdings=req.holdings
        )

        # 2. Fund Data Retrieval
        fund_map, warnings = await pipeline.resolve_portfolio_funds(portfolio.holdings)

        # 3. NAV History Fetch
        nav_histories = {}
        for key, fund in fund_map.items():
            if fund and fund.scheme_id.isdigit():
                nav_histories[fund.scheme_id] = await pipeline.primary_provider.get_nav_history(fund.scheme_id)

        # 4. Deterministic Analytics Engine
        analytics = analytics_engine.run_analysis(portfolio, fund_map, nav_histories)

        # 5. Evidence Engine
        evidence_dict = evidence_engine.generate_evidence_set(analytics)

        # 6 & 7 & 8 & 9. LLM Intelligence, Validation, Prioritization
        insights = await llm_engine.generate_and_prioritize_insights(
            portfolio.investor_profile, analytics, evidence_dict
        )

        # Portfolio Summary
        total_inv = sum(h.invested_amount for h in portfolio.holdings)
        total_curr = sum(
            h.current_value if h.current_value is not None and h.current_value > 0 else h.invested_amount
            for h in portfolio.holdings
        )

        summary = PortfolioSummary(
            total_invested_amount=round(total_inv, 2),
            total_current_value=round(total_curr, 2),
            number_of_funds=len(portfolio.holdings)
        )

        logger.info(f"[{req_id}] Analysis completed successfully. Generated {len(insights)} insights.")

        return PortfolioAnalysisResponse(
            request_id=req_id,
            portfolio_summary=summary,
            analytics=analytics,
            insights=insights,
            warnings=warnings
        )

    except Exception as e:
        logger.error(f"[{req_id}] Error analyzing portfolio: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Portfolio analysis error: {str(e)}")
