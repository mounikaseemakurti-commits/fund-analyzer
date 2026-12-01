import pytest
from app.schemas.investor import InvestorProfile, RiskProfileEnum, InvestmentGoalEnum
from app.schemas.portfolio import Portfolio, PortfolioHolding
from app.schemas.fund import Fund, AssetCategoryEnum, FundHolding
from app.analytics.allocation import calculate_allocations
from app.analytics.concentration import calculate_concentration
from app.analytics.overlap import calculate_overlap_matrix
from app.analytics.suitability import check_investor_suitability

def test_calculate_allocations():
    holdings = [
        PortfolioHolding(scheme_name="Fund A", scheme_id="101", invested_amount=60000.0),
        PortfolioHolding(scheme_name="Fund B", scheme_id="102", invested_amount=40000.0)
    ]
    fund_map = {
        "101": Fund(
            scheme_id="101",
            scheme_name="Fund A",
            amc_name="AMC A",
            category=AssetCategoryEnum.EQUITY,
            subcategory="Flexi Cap",
            nav=50.0
        ),
        "102": Fund(
            scheme_id="102",
            scheme_name="Fund B",
            amc_name="AMC B",
            category=AssetCategoryEnum.DEBT,
            subcategory="Liquid",
            nav=100.0
        )
    }

    total_val, asset_alloc, cat_alloc = calculate_allocations(holdings, fund_map)
    assert total_val == 100000.0
    assert len(asset_alloc) == 2
    
    eq_item = next(i for i in asset_alloc if i.category == "EQUITY")
    debt_item = next(i for i in asset_alloc if i.category == "DEBT")
    assert eq_item.weight_percentage == 60.0
    assert debt_item.weight_percentage == 40.0

def test_calculate_overlap_matrix():
    holdings = [
        PortfolioHolding(scheme_name="Fund A", scheme_id="101", invested_amount=50000.0),
        PortfolioHolding(scheme_name="Fund B", scheme_id="102", invested_amount=50000.0)
    ]
    fund_map = {
        "101": Fund(
            scheme_id="101",
            scheme_name="Fund A",
            amc_name="AMC A",
            category=AssetCategoryEnum.EQUITY,
            subcategory="Large Cap",
            nav=50.0,
            holdings=[
                FundHolding(fund_id="101", security_name="HDFC Bank", weight_percentage=10.0),
                FundHolding(fund_id="101", security_name="ICICI Bank", weight_percentage=8.0)
            ]
        ),
        "102": Fund(
            scheme_id="102",
            scheme_name="Fund B",
            amc_name="AMC B",
            category=AssetCategoryEnum.EQUITY,
            subcategory="Large Cap",
            nav=40.0,
            holdings=[
                FundHolding(fund_id="102", security_name="HDFC Bank", weight_percentage=9.0),
                FundHolding(fund_id="102", security_name="Infosys", weight_percentage=7.0)
            ]
        )
    }

    overlap = calculate_overlap_matrix(holdings, fund_map)
    assert len(overlap) == 1
    pair = overlap[0]
    assert pair.fund_a_id == "101"
    assert pair.fund_b_id == "102"
    # Weighted overlap = min(10.0, 9.0) for HDFC Bank = 9.0%
    assert pair.weighted_overlap_percentage == 9.0

def test_check_investor_suitability_mismatch():
    profile = InvestorProfile(
        age=65,
        risk_profile=RiskProfileEnum.CONSERVATIVE,
        investment_goal=InvestmentGoalEnum.CAPITAL_PRESERVATION,
        investment_horizon_years=2
    )
    # Conservative profile but portfolio has 90% equity
    holdings = [PortfolioHolding(scheme_name="Small Cap", scheme_id="103", invested_amount=90000.0)]
    fund_map = {
        "103": Fund(
            scheme_id="103",
            scheme_name="Small Cap",
            amc_name="AMC C",
            category=AssetCategoryEnum.EQUITY,
            subcategory="Small Cap",
            nav=30.0
        )
    }
    
    total_val, asset_alloc, cat_alloc = calculate_allocations(holdings, fund_map)
    suitability = check_investor_suitability(profile, asset_alloc, cat_alloc)
    
    assert suitability.is_suitable is False
    assert suitability.risk_match is False
