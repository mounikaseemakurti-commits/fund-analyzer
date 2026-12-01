import numpy as np
import pandas as pd
from typing import Dict, List, Optional
from app.schemas.fund import Fund
from app.schemas.analytics import RiskMetric
from app.core.thresholds import AnalyticsThresholds

def calculate_performance_metrics(
    fund_map: Dict[str, Fund],
    nav_histories: Dict[str, List[Dict[str, float]]],
    risk_free_rate: float = AnalyticsThresholds.RISK_FREE_RATE
) -> List[RiskMetric]:
    """
    Computes CAGR (1yr, 3yr), annualized volatility, Sharpe ratio, and Max Drawdown from daily NAV history.
    """
    metrics: List[RiskMetric] = []

    for key, fund in fund_map.items():
        history = nav_histories.get(fund.scheme_id, [])
        if not history or len(history) < 30:
            metrics.append(
                RiskMetric(
                    scheme_id=fund.scheme_id,
                    scheme_name=fund.scheme_name,
                    data_points=len(history),
                    status_message="Insufficient NAV history to compute risk metrics"
                )
            )
            continue

        try:
            df = pd.DataFrame(history)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date').reset_index(drop=True)
            df['nav'] = df['nav'].astype(float)

            latest_nav = df['nav'].iloc[-1]
            latest_date = df['date'].iloc[-1]

            # 1 Year CAGR
            one_yr_ago = latest_date - pd.Timedelta(days=365)
            df_1yr = df[df['date'] >= one_yr_ago]
            cagr_1yr = None
            if len(df_1yr) > 20:
                start_nav = df_1yr['nav'].iloc[0]
                days = (latest_date - df_1yr['date'].iloc[0]).days
                if days > 180 and start_nav > 0:
                    cagr_1yr = ((latest_nav / start_nav) ** (365.0 / days)) - 1.0

            # 3 Year CAGR
            three_yr_ago = latest_date - pd.Timedelta(days=3 * 365)
            df_3yr = df[df['date'] >= three_yr_ago]
            cagr_3yr = None
            if len(df_3yr) > 100:
                start_nav_3 = df_3yr['nav'].iloc[0]
                days_3 = (latest_date - df_3yr['date'].iloc[0]).days
                if days_3 > 700 and start_nav_3 > 0:
                    cagr_3yr = ((latest_nav / start_nav_3) ** (365.0 / days_3)) - 1.0

            # Daily Log Returns
            df['daily_return'] = np.log(df['nav'] / df['nav'].shift(1))
            daily_returns = df['daily_return'].dropna()

            daily_std = daily_returns.std()
            ann_volatility = daily_std * np.sqrt(252) if not np.isnan(daily_std) else None

            # Sharpe Ratio
            sharpe = None
            ret_estimate = cagr_1yr if cagr_1yr is not None else 0.12
            if ann_volatility and ann_volatility > 0:
                sharpe = (ret_estimate - risk_free_rate) / ann_volatility

            # Max Drawdown
            rolling_max = df['nav'].cummax()
            drawdown = (df['nav'] - rolling_max) / rolling_max
            max_drawdown = float(drawdown.min())

            metrics.append(
                RiskMetric(
                    scheme_id=fund.scheme_id,
                    scheme_name=fund.scheme_name,
                    cagr_1yr=round(cagr_1yr * 100.0, 2) if cagr_1yr is not None else None,
                    cagr_3yr=round(cagr_3yr * 100.0, 2) if cagr_3yr is not None else None,
                    annualized_volatility=round(ann_volatility * 100.0, 2) if ann_volatility is not None else None,
                    sharpe_ratio=round(sharpe, 2) if sharpe is not None else None,
                    max_drawdown=round(max_drawdown * 100.0, 2) if max_drawdown is not None else None,
                    data_points=len(df)
                )
            )
        except Exception as e:
            metrics.append(
                RiskMetric(
                    scheme_id=fund.scheme_id,
                    scheme_name=fund.scheme_name,
                    data_points=len(history),
                    status_message=f"Performance calculation error: {str(e)}"
                )
            )

    return metrics
