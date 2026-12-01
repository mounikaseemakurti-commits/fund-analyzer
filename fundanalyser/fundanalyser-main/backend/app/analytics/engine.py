from typing import Dict, List
from app.schemas.portfolio import Portfolio
from app.schemas.fund import Fund
from app.schemas.api import AnalyticsSummary
from app.analytics.allocation import calculate_allocations
from app.analytics.concentration import calculate_concentration
from app.analytics.overlap import calculate_overlap_matrix
from app.analytics.performance import calculate_performance_metrics
from app.analytics.suitability import check_investor_suitability
from app.analytics.anomalies import detect_portfolio_anomalies

class DeterministicAnalyticsEngine:
    def __init__(self):
        pass

    def run_analysis(
        self,
        portfolio: Portfolio,
        fund_map: Dict[str, Fund],
        nav_histories: Dict[str, List[Dict[str, float]]]
    ) -> AnalyticsSummary:
        """
        Executes the entire suite of deterministic analytics and returns AnalyticsSummary.
        """
        total_val, asset_allocation, category_allocation = calculate_allocations(
            portfolio.holdings, fund_map
        )

        concentration = calculate_concentration(
            portfolio.holdings, fund_map, total_val, category_allocation
        )

        overlap_matrix = calculate_overlap_matrix(
            portfolio.holdings, fund_map
        )

        risk_metrics = calculate_performance_metrics(
            fund_map, nav_histories
        )

        suitability = check_investor_suitability(
            portfolio.investor_profile, asset_allocation, category_allocation
        )

        anomalies = detect_portfolio_anomalies(
            portfolio.holdings, fund_map, total_val, asset_allocation
        )

        return AnalyticsSummary(
            asset_allocation=asset_allocation,
            category_allocation=category_allocation,
            concentration=concentration,
            overlap_matrix=overlap_matrix,
            risk_metrics=risk_metrics,
            suitability=suitability,
            anomalies=anomalies
        )
