import uuid
from typing import Dict, List
from app.schemas.investor import InvestorProfile
from app.schemas.api import AnalyticsSummary
from app.schemas.evidence import Evidence
from app.schemas.insight import Insight, InsightPriorityEnum, InsightCategoryEnum
from app.llm.base import LLMInterface
from app.core.thresholds import AnalyticsThresholds

class MockLLMProvider(LLMInterface):
    async def generate_insights(
        self,
        investor_profile: InvestorProfile,
        analytics: AnalyticsSummary,
        evidence_dict: Dict[str, Evidence]
    ) -> List[Insight]:
        insights: List[Insight] = []

        # 1. Overlap Insight
        high_overlaps = [p for p in analytics.overlap_matrix if p.weighted_overlap_percentage >= AnalyticsThresholds.HIGH_STOCK_OVERLAP_THRESHOLD_PCT]
        if high_overlaps:
            top_overlap = high_overlaps[0]
            ev_id = f"ev_overlap_{top_overlap.fund_a_id}_{top_overlap.fund_b_id}"
            ev = evidence_dict.get(ev_id) or list(evidence_dict.values())[0]

            stocks_list = ", ".join([s["stock"] for s in top_overlap.overlapping_stocks[:3]])
            dyn_confidence = round(min(1.0, max(0.6, ev.confidence)), 2)

            insights.append(
                Insight(
                    insight_id=f"ins_{uuid.uuid4().hex[:8]}",
                    priority=InsightPriorityEnum.HIGH,
                    category=InsightCategoryEnum.OVERLAP,
                    title=f"Significant Stock Overlap ({top_overlap.weighted_overlap_percentage}%) Between Schemes",
                    finding=f"'{top_overlap.fund_a_name}' and '{top_overlap.fund_b_name}' share a {top_overlap.weighted_overlap_percentage}% weighted stock overlap. Key overlapping holdings include {stocks_list}.",
                    why_it_matters="Holding overlapping equity schemes creates false diversification. While you hold separate mutual funds, they invest in the exact same underlying companies, compounding stock-specific risk.",
                    evidence=[ev],
                    confidence=dyn_confidence,
                    limitations=["Stock holdings reflect the latest monthly AMC SEBI disclosures."],
                    suggested_action="Consider consolidating overlapping schemes into a single flagship fund to optimize expense ratios and reduce duplicate stock exposure."
                )
            )

        # 2. Concentration HHI Insight
        hhi = analytics.concentration
        if hhi.status in ["HIGH_CONCENTRATION", "MODERATE_CONCENTRATION"]:
            ev = evidence_dict.get("ev_concentration_hhi") or list(evidence_dict.values())[0]
            priority = InsightPriorityEnum.HIGH if hhi.status == "HIGH_CONCENTRATION" else InsightPriorityEnum.MEDIUM
            dyn_confidence = round(min(1.0, max(0.6, ev.confidence)), 2)

            insights.append(
                Insight(
                    insight_id=f"ins_{uuid.uuid4().hex[:8]}",
                    priority=priority,
                    category=InsightCategoryEnum.CONCENTRATION,
                    title=f"Portfolio Concentration Risk Detected (HHI: {hhi.hhi_index})",
                    finding=f"Your top scheme '{hhi.top_fund_name}' represents {hhi.top_fund_weight}% of total portfolio value, leading to a Herfindahl Index of {hhi.hhi_index}.",
                    why_it_matters="High single-fund or category concentration leaves your wealth vulnerable to manager underperformance or localized sector downturns.",
                    evidence=[ev],
                    confidence=dyn_confidence,
                    limitations=["Calculated across active mutual fund holdings."],
                    suggested_action="Rebalance portfolio allocations to ensure no single mutual fund scheme exceeds recommended weight limits."
                )
            )

        # 3. Investor Suitability Insight (Only emitted when there is a true suitability mismatch!)
        suitability = analytics.suitability
        if not suitability.is_suitable:
            ev = evidence_dict.get("ev_suitability_check") or list(evidence_dict.values())[0]
            priority = InsightPriorityEnum.HIGH if not suitability.risk_match else InsightPriorityEnum.MEDIUM
            dyn_confidence = round(min(1.0, max(0.6, ev.confidence)), 2)

            insights.append(
                Insight(
                    insight_id=f"ins_{uuid.uuid4().hex[:8]}",
                    priority=priority,
                    category=InsightCategoryEnum.SUITABILITY,
                    title=f"Portfolio Risk Profile Mismatch with {investor_profile.risk_profile.value} Goal",
                    finding=f"Your portfolio maintains {suitability.equity_weight_pct}% equity exposure against a recommended benchmark target of {suitability.recommended_equity_pct}% for a {investor_profile.risk_profile.value} investor.",
                    why_it_matters=f"For an investor seeking {investor_profile.investment_goal.value} over {investor_profile.investment_horizon_years} years, unaligned volatility can result in sharp portfolio drawdowns during market corrections.",
                    evidence=[ev],
                    confidence=dyn_confidence,
                    limitations=["Suitability check assumes standard SEBI risk profile bandwidths."],
                    suggested_action="Adjust asset allocation towards debt or liquid funds to realign with your stated risk tolerance."
                )
            )

        # 4. Anomaly Insight
        if analytics.anomalies:
            top_anom = analytics.anomalies[0]
            ev = list(evidence_dict.values())[0]
            dyn_confidence = round(min(1.0, max(0.6, ev.confidence * 0.9)), 2)

            insights.append(
                Insight(
                    insight_id=f"ins_{uuid.uuid4().hex[:8]}",
                    priority=InsightPriorityEnum.MEDIUM,
                    category=InsightCategoryEnum.ANOMALY,
                    title=f"Portfolio Structural Anomaly: {top_anom.anomaly_type.replace('_', ' ').title()}",
                    finding=top_anom.description,
                    why_it_matters="Structural anomalies reduce net investment returns over time due to expense friction or excessive tracking complexity.",
                    evidence=[ev],
                    confidence=dyn_confidence,
                    limitations=["Evaluated based on current scheme expense ratios and fund count."],
                    suggested_action="Review affected schemes and streamline fund selection."
                )
            )

        # Fallback if no risk flags or mismatch detected
        if not insights:
            ev = list(evidence_dict.values())[0]
            insights.append(
                Insight(
                    insight_id=f"ins_{uuid.uuid4().hex[:8]}",
                    priority=InsightPriorityEnum.LOW,
                    category=InsightCategoryEnum.ALLOCATION,
                    title="Portfolio Asset Allocation & Alignment Review",
                    finding="Current portfolio asset allocation and risk profile are well aligned across asset categories.",
                    why_it_matters="Maintaining a structured asset allocation helps smooth out long-term returns.",
                    evidence=[ev],
                    confidence=0.90,
                    limitations=[],
                    suggested_action="Continue periodic rebalancing on an annual basis."
                )
            )

        return insights
