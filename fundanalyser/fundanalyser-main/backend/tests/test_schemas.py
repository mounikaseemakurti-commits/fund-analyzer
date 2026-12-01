import pytest
from pydantic import ValidationError
from app.schemas.investor import InvestorProfile, RiskProfileEnum, InvestmentGoalEnum
from app.schemas.portfolio import PortfolioHolding, Portfolio

def test_investor_profile_valid():
    profile = InvestorProfile(
        investor_id="inv_123",
        age=30,
        risk_profile=RiskProfileEnum.AGGRESSIVE,
        investment_goal=InvestmentGoalEnum.WEALTH_CREATION,
        investment_horizon_years=10
    )
    assert profile.age == 30
    assert profile.risk_profile == RiskProfileEnum.AGGRESSIVE

def test_investor_profile_invalid_age():
    with pytest.raises(ValidationError):
        InvestorProfile(
            investor_id="inv_123",
            age=12,  # Too young (< 18)
            risk_profile=RiskProfileEnum.AGGRESSIVE,
            investment_goal=InvestmentGoalEnum.WEALTH_CREATION,
            investment_horizon_years=10
        )

def test_portfolio_holding_invalid_amount():
    with pytest.raises(ValidationError):
        PortfolioHolding(
            scheme_name="Test Scheme",
            invested_amount=-5000.0  # Invalid negative amount
        )

def test_portfolio_empty_holdings():
    profile = InvestorProfile(
        age=35,
        risk_profile=RiskProfileEnum.MODERATE,
        investment_goal=InvestmentGoalEnum.RETIREMENT,
        investment_horizon_years=15
    )
    with pytest.raises(ValidationError):
        Portfolio(
            portfolio_id="p1",
            investor_profile=profile,
            holdings=[]  # Empty holdings list not allowed
        )
