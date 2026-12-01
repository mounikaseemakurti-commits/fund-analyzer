import uuid
from datetime import date
from typing import Dict, List
from app.schemas.evidence import Evidence
from app.schemas.api import AnalyticsSummary

class EvidenceEngine:
    def generate_evidence_set(
        self, analytics: AnalyticsSummary
    ) -> Dict[str, Evidence]:
        """
        Generates a comprehensive dictionary of Evidence objects from AnalyticsSummary.
        """
        evidence_dict: Dict[str, Evidence] = {}

        # 1. Asset Allocation Evidence
        for item in analytics.asset_allocation:
            ev_id = f"ev_asset_alloc_{item.category.lower()}"
            evidence_dict[ev_id] = Evidence(
                evidence_id=ev_id,
                source="DETERMINISTIC_ANALYTICS",
                source_reference="app.analytics.allocation.calculate_allocations",
                data_date=date.today(),
                field=f"asset_allocation.{item.category}",
                value=item.weight_percentage,
                transformation="Sum of holding values in category / Total portfolio value * 100",
                confidence=1.0
            )

        # 2. Category Allocation Evidence
        for item in analytics.category_allocation:
            clean_sub = item.subcategory.replace(" ", "_").lower()
            ev_id = f"ev_cat_alloc_{clean_sub}"
            evidence_dict[ev_id] = Evidence(
                evidence_id=ev_id,
                source="DETERMINISTIC_ANALYTICS",
                source_reference="app.analytics.allocation.calculate_allocations",
                data_date=date.today(),
                field=f"category_allocation.{item.subcategory}",
                value=item.weight_percentage,
                transformation="Sum of holding values in subcategory / Total portfolio value * 100",
                confidence=1.0
            )

        # 3. Concentration HHI Evidence
        ev_hhi = "ev_concentration_hhi"
        evidence_dict[ev_hhi] = Evidence(
            evidence_id=ev_hhi,
            source="DETERMINISTIC_ANALYTICS",
            source_reference="app.analytics.concentration.calculate_concentration",
            data_date=date.today(),
            field="concentration.hhi_index",
            value=analytics.concentration.hhi_index,
            transformation="Sum of squared fund weight percentages",
            confidence=1.0
        )

        # 4. Stock Overlap Evidence
        for pair in analytics.overlap_matrix:
            if pair.weighted_overlap_percentage > 15.0:
                ev_id = f"ev_overlap_{pair.fund_a_id}_{pair.fund_b_id}"
                evidence_dict[ev_id] = Evidence(
                    evidence_id=ev_id,
                    source="DETERMINISTIC_ANALYTICS",
                    source_reference="app.analytics.overlap.calculate_overlap_matrix",
                    data_date=date.today(),
                    field=f"stock_overlap.{pair.fund_a_name}_vs_{pair.fund_b_name}",
                    value=pair.weighted_overlap_percentage,
                    transformation="Sum of minimum stock weights for intersecting holdings",
                    confidence=1.0
                )

        # 5. Suitability Evidence
        ev_suit = "ev_suitability_check"
        evidence_dict[ev_suit] = Evidence(
            evidence_id=ev_suit,
            source="DETERMINISTIC_ANALYTICS",
            source_reference="app.analytics.suitability.check_investor_suitability",
            data_date=date.today(),
            field="suitability.is_suitable",
            value=analytics.suitability.is_suitable,
            transformation=f"Equity weight {analytics.suitability.equity_weight_pct}% vs target {analytics.suitability.recommended_equity_pct}%",
            confidence=1.0
        )

        return evidence_dict
