from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field
from app.schemas.evidence import Evidence

class AnalysisResult(BaseModel):
    metric_name: str = Field(..., description="Name of analyzed financial metric")
    metric_value: Any = Field(..., description="Calculated metric value")
    calculation_method: str = Field(..., description="Formula or procedure used")
    calculated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    evidence: List[Evidence] = Field(default_factory=list, description="Evidence supporting this result")

class AssetAllocationItem(BaseModel):
    category: str
    amount: float
    weight_percentage: float

class CategoryAllocationItem(BaseModel):
    subcategory: str
    amount: float
    weight_percentage: float

class ConcentrationMetric(BaseModel):
    hhi_index: float = Field(..., description="Herfindahl-Hirschman Index (0 to 10,000)")
    status: str = Field(..., description="WELL_DIVERSIFIED, MODERATE_CONCENTRATION, HIGH_CONCENTRATION")
    top_fund_weight: float
    top_category_weight: float
    top_fund_name: str
    top_category_name: str

class OverlapPair(BaseModel):
    fund_a_id: str
    fund_a_name: str
    fund_b_id: str
    fund_b_name: str
    jaccard_overlap_percentage: float
    weighted_overlap_percentage: float
    overlapping_stocks: List[Dict[str, Any]] = Field(default_factory=list)

class RiskMetric(BaseModel):
    scheme_id: str
    scheme_name: str
    cagr_1yr: Optional[float] = None
    cagr_3yr: Optional[float] = None
    annualized_volatility: Optional[float] = None
    sharpe_ratio: Optional[float] = None
    max_drawdown: Optional[float] = None
    data_points: int = 0
    status_message: Optional[str] = None

class SuitabilityCheck(BaseModel):
    is_suitable: bool
    equity_weight_pct: float
    recommended_equity_pct: float
    horizon_match: bool
    risk_match: bool
    summary: str

class PortfolioAnomaly(BaseModel):
    anomaly_type: str
    severity: str  # HIGH, MEDIUM, LOW
    description: str
    affected_funds: List[str] = Field(default_factory=list)
