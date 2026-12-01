from typing import Dict, List
from app.schemas.portfolio import PortfolioHolding
from app.schemas.fund import Fund
from app.schemas.analytics import PortfolioAnomaly, AssetAllocationItem
from app.core.thresholds import AnalyticsThresholds

def detect_portfolio_anomalies(
    holdings: List[PortfolioHolding],
    fund_map: Dict[str, Fund],
    total_val: float,
    asset_allocation: List[AssetAllocationItem]
) -> List[PortfolioAnomaly]:
    """
    Detects portfolio anomalies: excess fund count, single fund dominance, high expense ratios.
    """
    anomalies: List[PortfolioAnomaly] = []

    if total_val <= 0:
        total_val = 1.0

    # 1. Excess Fund Count
    if len(holdings) > AnalyticsThresholds.MAX_RECOMMENDED_FUND_COUNT:
        anomalies.append(
            PortfolioAnomaly(
                anomaly_type="EXCESS_FUND_COUNT",
                severity="MEDIUM",
                description=f"Portfolio contains {len(holdings)} funds, exceeding the recommended limit of {AnalyticsThresholds.MAX_RECOMMENDED_FUND_COUNT} funds.",
                affected_funds=[h.scheme_name for h in holdings]
            )
        )

    # 2. Single Fund Dominance (> 40% weight)
    for h in holdings:
        val = h.current_value if h.current_value is not None else h.invested_amount
        weight = (val / total_val) * 100.0
        if weight > AnalyticsThresholds.SINGLE_FUND_DOMINANCE_WEIGHT_PCT:
            anomalies.append(
                PortfolioAnomaly(
                    anomaly_type="SINGLE_FUND_DOMINANCE",
                    severity="HIGH",
                    description=f"Fund '{h.scheme_name}' commands {round(weight, 2)}% of total portfolio value (threshold: {AnalyticsThresholds.SINGLE_FUND_DOMINANCE_WEIGHT_PCT}%).",
                    affected_funds=[h.scheme_name]
                )
            )

    # 3. High Expense Ratio Drag (> 1.8%)
    high_expense_funds = []
    for h in holdings:
        key = h.scheme_id or h.scheme_name
        fund = fund_map.get(key) or fund_map.get(h.scheme_name) or fund_map.get(h.scheme_id or "")
        if fund and fund.expense_ratio and fund.expense_ratio > AnalyticsThresholds.HIGH_EXPENSE_RATIO_THRESHOLD_PCT:
            high_expense_funds.append(f"{fund.scheme_name} ({fund.expense_ratio}%)")

    if high_expense_funds:
        anomalies.append(
            PortfolioAnomaly(
                anomaly_type="HIGH_EXPENSE_DRAG",
                severity="MEDIUM",
                description=f"Portions of the portfolio carry annual expense ratios above {AnalyticsThresholds.HIGH_EXPENSE_RATIO_THRESHOLD_PCT}%.",
                affected_funds=high_expense_funds
            )
        )

    return anomalies
