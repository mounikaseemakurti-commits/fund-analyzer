"""
Centralized Configuration for Financial Analytics Thresholds and Assumptions.
"""

class AnalyticsThresholds:
    # Risk-Free Interest Rate (Used for Sharpe Ratio calculation)
    # Assumption: Indian 10-Year Sovereign Repo / Treasury yield baseline (6.5% per annum)
    RISK_FREE_RATE: float = 0.065

    # Concentration Analysis (Herfindahl-Hirschman Index - HHI)
    # HHI = Sum(weight_pct^2). Scale: 0 to 10,000
    HHI_WELL_DIVERSIFIED_LIMIT: float = 1500.0
    HHI_HIGH_CONCENTRATION_LIMIT: float = 2500.0
    SINGLE_FUND_DOMINANCE_WEIGHT_PCT: float = 40.0
    SINGLE_CATEGORY_DOMINANCE_WEIGHT_PCT: float = 65.0

    # Stock-Level Fund Overlap Matrix
    HIGH_STOCK_OVERLAP_THRESHOLD_PCT: float = 20.0
    MODERATE_STOCK_OVERLAP_THRESHOLD_PCT: float = 10.0

    # Investor Risk Profile Suitability Allocation Limits
    # Equity Allocation Ranges (Min / Target / Max %)
    CONSERVATIVE_EQUITY_MAX_PCT: float = 40.0
    CONSERVATIVE_SMALL_CAP_MAX_PCT: float = 5.0
    CONSERVATIVE_MIN_HORIZON_YEARS: int = 1

    MODERATE_EQUITY_MAX_PCT: float = 75.0
    MODERATE_SMALL_CAP_MAX_PCT: float = 15.0
    MODERATE_MIN_HORIZON_YEARS: int = 3

    AGGRESSIVE_EQUITY_MIN_PCT: float = 40.0
    AGGRESSIVE_EQUITY_TARGET_PCT: float = 85.0
    AGGRESSIVE_SMALL_CAP_MAX_PCT: float = 35.0
    AGGRESSIVE_MIN_HORIZON_YEARS: int = 5

    # Portfolio Anomalies
    MAX_RECOMMENDED_FUND_COUNT: int = 10
    HIGH_EXPENSE_RATIO_THRESHOLD_PCT: float = 1.8
