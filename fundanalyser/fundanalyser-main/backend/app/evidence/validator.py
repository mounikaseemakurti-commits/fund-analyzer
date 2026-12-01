from typing import List, Tuple
from app.schemas.insight import Insight
from app.schemas.evidence import Evidence

class EvidenceValidator:
    @staticmethod
    def validate_insight_evidence(insight: Insight) -> Tuple[bool, List[str]]:
        """
        Validates that an Insight has non-empty evidence, valid confidence, and no missing fields.
        Returns (is_valid, list_of_reasons).
        """
        reasons = []

        if not insight.evidence:
            reasons.append(f"Insight '{insight.title}' has no attached evidence objects.")

        for idx, ev in enumerate(insight.evidence):
            if not ev.evidence_id:
                reasons.append(f"Insight '{insight.title}' evidence #{idx} missing evidence_id.")
            if not ev.source:
                reasons.append(f"Insight '{insight.title}' evidence #{idx} missing source.")
            if ev.confidence < 0.5:
                reasons.append(f"Insight '{insight.title}' evidence #{idx} confidence ({ev.confidence}) below threshold 0.5.")

        is_valid = len(reasons) == 0
        return is_valid, reasons
