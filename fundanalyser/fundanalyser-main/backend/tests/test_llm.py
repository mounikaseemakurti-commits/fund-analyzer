import pytest
from app.schemas.investor import InvestorProfile, RiskProfileEnum, InvestmentGoalEnum
from app.schemas.portfolio import PortfolioHolding
from app.schemas.fund import Fund, AssetCategoryEnum
from app.analytics.engine import DeterministicAnalyticsEngine
from app.evidence.engine import EvidenceEngine
from app.llm.engine import LLMEngine
from app.schemas.portfolio import Portfolio

@pytest.mark.asyncio
async def test_llm_engine_mock_generation():
    profile = InvestorProfile(
        age=30,
        risk_profile=RiskProfileEnum.AGGRESSIVE,
        investment_goal=InvestmentGoalEnum.WEALTH_CREATION,
        investment_horizon_years=10
    )
    holdings = [
        PortfolioHolding(scheme_name="Parag Parikh Flexi Cap", scheme_id="122639", invested_amount=60000.0),
        PortfolioHolding(scheme_name="HDFC Top 100", scheme_id="119063", invested_amount=40000.0)
    ]
    portfolio = Portfolio(investor_profile=profile, holdings=holdings)

    fund_map = {
        "122639": Fund(
            scheme_id="122639",
            scheme_name="Parag Parikh Flexi Cap",
            amc_name="PPFAS",
            category=AssetCategoryEnum.EQUITY,
            subcategory="Flexi Cap",
            nav=75.0
        ),
        "119063": Fund(
            scheme_id="119063",
            scheme_name="HDFC Top 100",
            amc_name="HDFC",
            category=AssetCategoryEnum.EQUITY,
            subcategory="Large Cap",
            nav=1100.0
        )
    }

    analytics_engine = DeterministicAnalyticsEngine()
    analytics = analytics_engine.run_analysis(portfolio, fund_map, {})

    ev_engine = EvidenceEngine()
    evidence_dict = ev_engine.generate_evidence_set(analytics)

    llm_engine = LLMEngine(provider_name="mock")
    insights = await llm_engine.generate_and_prioritize_insights(profile, analytics, evidence_dict)

    assert len(insights) >= 1
    assert len(insights) <= 5
    for ins in insights:
        assert ins.priority in ["HIGH", "MEDIUM", "LOW"]
        assert len(ins.evidence) >= 1

@pytest.mark.asyncio
async def test_llm_engine_grok_fallback():
    profile = InvestorProfile(
        age=30,
        risk_profile=RiskProfileEnum.AGGRESSIVE,
        investment_goal=InvestmentGoalEnum.WEALTH_CREATION,
        investment_horizon_years=10
    )
    holdings = [
        PortfolioHolding(scheme_name="Parag Parikh Flexi Cap", scheme_id="122639", invested_amount=60000.0)
    ]
    portfolio = Portfolio(investor_profile=profile, holdings=holdings)
    fund_map = {
        "122639": Fund(
            scheme_id="122639",
            scheme_name="Parag Parikh Flexi Cap",
            amc_name="PPFAS",
            category=AssetCategoryEnum.EQUITY,
            subcategory="Flexi Cap",
            nav=75.0
        )
    }
    analytics = DeterministicAnalyticsEngine().run_analysis(portfolio, fund_map, {})
    evidence_dict = EvidenceEngine().generate_evidence_set(analytics)

    llm_engine = LLMEngine(provider_name="grok")
    insights = await llm_engine.generate_and_prioritize_insights(profile, analytics, evidence_dict)
    assert len(insights) >= 1
