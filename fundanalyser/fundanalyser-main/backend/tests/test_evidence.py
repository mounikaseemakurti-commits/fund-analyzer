import pytest
from pydantic import ValidationError
from app.schemas.insight import Insight, InsightPriorityEnum, InsightCategoryEnum
from app.schemas.evidence import Evidence
from app.evidence.validator import EvidenceValidator

def test_evidence_validator_valid():
    ev = Evidence(
        evidence_id="ev_1",
        source="TEST_SOURCE",
        source_reference="test.ref",
        field="test_field",
        value=100.0,
        confidence=0.9
    )
    insight = Insight(
        insight_id="ins_1",
        priority=InsightPriorityEnum.HIGH,
        category=InsightCategoryEnum.ALLOCATION,
        title="Test Title",
        finding="Test Finding",
        why_it_matters="Test Why",
        evidence=[ev],
        confidence=0.9,
        suggested_action="Test Action"
    )

    is_valid, reasons = EvidenceValidator.validate_insight_evidence(insight)
    assert is_valid is True
    assert len(reasons) == 0

def test_evidence_validator_missing_evidence_raises_validation_error():
    with pytest.raises(ValidationError):
        Insight(
            insight_id="ins_1",
            priority=InsightPriorityEnum.HIGH,
            category=InsightCategoryEnum.ALLOCATION,
            title="Test Title",
            finding="Test Finding",
            why_it_matters="Test Why",
            evidence=[],  # Empty list violates Pydantic min_length=1 constraint
            confidence=0.9,
            suggested_action="Test Action"
        )
