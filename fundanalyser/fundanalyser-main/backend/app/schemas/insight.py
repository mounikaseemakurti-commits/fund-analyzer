from enum import Enum
from typing import List
from pydantic import BaseModel, Field
from app.schemas.evidence import Evidence

class InsightPriorityEnum(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

class InsightCategoryEnum(str, Enum):
    ALLOCATION = "ALLOCATION"
    CONCENTRATION = "CONCENTRATION"
    OVERLAP = "OVERLAP"
    RISK_PERFORMANCE = "RISK_PERFORMANCE"
    SUITABILITY = "SUITABILITY"
    ANOMALY = "ANOMALY"

class Insight(BaseModel):
    insight_id: str = Field(..., description="Unique insight identifier")
    priority: InsightPriorityEnum = Field(..., description="Priority rank: HIGH, MEDIUM, LOW")
    category: InsightCategoryEnum = Field(..., description="Functional domain of finding")
    title: str = Field(..., max_length=120, description="Concise headline for investor")
    finding: str = Field(..., description="Fact-based summary of observed findings")
    why_it_matters: str = Field(..., description="Explanation of impact on investor's goals")
    evidence: List[Evidence] = Field(..., min_length=1, description="Supporting evidence items")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score")
    limitations: List[str] = Field(default_factory=list, description="Explicit disclosures or data gaps")
    suggested_action: str = Field(..., description="Cautious, actionable recommendation")
