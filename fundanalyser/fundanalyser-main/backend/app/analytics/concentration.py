from typing import Dict, List
from app.schemas.portfolio import PortfolioHolding
from app.schemas.fund import Fund
from app.schemas.analytics import ConcentrationMetric, CategoryAllocationItem
from app.core.thresholds import AnalyticsThresholds

def calculate_concentration(
    holdings: List[PortfolioHolding],
    fund_map: Dict[str, Fund],
    total_val: float,
    category_allocations: List[CategoryAllocationItem]
) -> ConcentrationMetric:
    """
    Computes Herfindahl-Hirschman Index (HHI) for fund weight concentration.
    HHI = Sum((weight_pct)^2)
    HHI < 1500: WELL_DIVERSIFIED
    1500 <= HHI <= 2500: MODERATE_CONCENTRATION
    HHI > 2500: HIGH_CONCENTRATION
    """
    if total_val <= 0:
        total_val = 1.0

    fund_weights: Dict[str, float] = {}
    for h in holdings:
        val = h.current_value if h.current_value is not None else h.invested_amount
        name = h.scheme_name
        fund_weights[name] = fund_weights.get(name, 0.0) + (val / total_val) * 100.0

    hhi = sum(w ** 2 for w in fund_weights.values())

    if hhi < AnalyticsThresholds.HHI_WELL_DIVERSIFIED_LIMIT:
        status = "WELL_DIVERSIFIED"
    elif hhi <= AnalyticsThresholds.HHI_HIGH_CONCENTRATION_LIMIT:
        status = "MODERATE_CONCENTRATION"
    else:
        status = "HIGH_CONCENTRATION"

    # Find top fund
    top_fund_name = max(fund_weights.items(), key=lambda x: x[1])[0] if fund_weights else "N/A"
    top_fund_weight = fund_weights.get(top_fund_name, 0.0)

    # Find top category
    top_cat = category_allocations[0] if category_allocations else None
    top_category_name = top_cat.subcategory if top_cat else "N/A"
    top_category_weight = top_cat.weight_percentage if top_cat else 0.0

    return ConcentrationMetric(
        hhi_index=round(hhi, 2),
        status=status,
        top_fund_weight=round(top_fund_weight, 2),
        top_category_weight=round(top_category_weight, 2),
        top_fund_name=top_fund_name,
        top_category_name=top_category_name
    )
