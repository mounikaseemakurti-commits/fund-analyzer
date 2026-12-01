from typing import List
from app.schemas.investor import InvestorProfile, RiskProfileEnum
from app.schemas.analytics import AssetAllocationItem, CategoryAllocationItem, SuitabilityCheck
from app.core.thresholds import AnalyticsThresholds

def check_investor_suitability(
    profile: InvestorProfile,
    asset_allocation: List[AssetAllocationItem],
    category_allocation: List[CategoryAllocationItem]
) -> SuitabilityCheck:
    """
    Evaluates investor profile suitability against actual portfolio composition.
    """
    equity_item = next((item for item in asset_allocation if item.category == "EQUITY"), None)
    equity_pct = equity_item.weight_percentage if equity_item else 0.0

    small_cap_item = next((item for item in category_allocation if "Small" in item.subcategory), None)
    small_cap_pct = small_cap_item.weight_percentage if small_cap_item else 0.0

    # Determine recommended equity percentage by risk profile from thresholds config
    if profile.risk_profile == RiskProfileEnum.CONSERVATIVE:
        target_equity_pct = 25.0
        max_equity_pct = AnalyticsThresholds.CONSERVATIVE_EQUITY_MAX_PCT
        max_small_cap_pct = AnalyticsThresholds.CONSERVATIVE_SMALL_CAP_MAX_PCT
        min_horizon_years = AnalyticsThresholds.CONSERVATIVE_MIN_HORIZON_YEARS
    elif profile.risk_profile == RiskProfileEnum.MODERATE:
        target_equity_pct = 60.0
        max_equity_pct = AnalyticsThresholds.MODERATE_EQUITY_MAX_PCT
        max_small_cap_pct = AnalyticsThresholds.MODERATE_SMALL_CAP_MAX_PCT
        min_horizon_years = AnalyticsThresholds.MODERATE_MIN_HORIZON_YEARS
    else:  # AGGRESSIVE
        target_equity_pct = AnalyticsThresholds.AGGRESSIVE_EQUITY_TARGET_PCT
        max_equity_pct = 95.0
        max_small_cap_pct = AnalyticsThresholds.AGGRESSIVE_SMALL_CAP_MAX_PCT
        min_horizon_years = AnalyticsThresholds.AGGRESSIVE_MIN_HORIZON_YEARS

    horizon_match = profile.investment_horizon_years >= min_horizon_years

    # Check risk profile match
    risk_match = True
    reasons = []

    if profile.risk_profile == RiskProfileEnum.CONSERVATIVE and equity_pct > max_equity_pct:
        risk_match = False
        reasons.append(f"Equity allocation of {equity_pct}% exceeds conservative threshold of {max_equity_pct}%.")

    if profile.risk_profile == RiskProfileEnum.MODERATE and equity_pct > max_equity_pct:
        risk_match = False
        reasons.append(f"Equity allocation of {equity_pct}% exceeds moderate risk threshold of {max_equity_pct}%.")

    if profile.risk_profile in [RiskProfileEnum.CONSERVATIVE, RiskProfileEnum.MODERATE] and small_cap_pct > max_small_cap_pct:
        risk_match = False
        reasons.append(f"Small-cap exposure of {small_cap_pct}% exceeds recommended threshold of {max_small_cap_pct}% for a {profile.risk_profile.value} investor.")

    if profile.risk_profile == RiskProfileEnum.AGGRESSIVE and equity_pct < AnalyticsThresholds.AGGRESSIVE_EQUITY_MIN_PCT:
        risk_match = False
        reasons.append(f"Equity allocation of {equity_pct}% is below aggressive investor target of {target_equity_pct}%.")

    if not horizon_match:
        reasons.append(f"Investment horizon of {profile.investment_horizon_years} year(s) is short for high-volatility funds (minimum recommended: {min_horizon_years} years).")

    is_suitable = risk_match and horizon_match

    summary = (
        "Portfolio alignment is suitable for target profile."
        if is_suitable
        else " ".join(reasons)
    )

    return SuitabilityCheck(
        is_suitable=is_suitable,
        equity_weight_pct=round(equity_pct, 2),
        recommended_equity_pct=target_equity_pct,
        horizon_match=horizon_match,
        risk_match=risk_match,
        summary=summary
    )
