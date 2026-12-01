from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field
from app.schemas.investor import InvestorProfile
from app.schemas.portfolio import Portfolio, PortfolioHolding
from app.schemas.analytics import (
    AssetAllocationItem,
    CategoryAllocationItem,
    ConcentrationMetric,
    OverlapPair,
    RiskMetric,
    SuitabilityCheck,
    PortfolioAnomaly
)
from app.schemas.insight import Insight

class PortfolioAnalysisRequest(BaseModel):
    investor_profile: InvestorProfile
    holdings: List[PortfolioHolding]

class PortfolioSummary(BaseModel):
    total_invested_amount: float
    total_current_value: float
    number_of_funds: int

class AnalyticsSummary(BaseModel):
    asset_allocation: List[AssetAllocationItem]
    category_allocation: List[CategoryAllocationItem]
    concentration: ConcentrationMetric
    overlap_matrix: List[OverlapPair]
    risk_metrics: List[RiskMetric]
    suitability: SuitabilityCheck
    anomalies: List[PortfolioAnomaly]

class PortfolioAnalysisResponse(BaseModel):
    request_id: str
    processed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    portfolio_summary: PortfolioSummary
    analytics: AnalyticsSummary
    insights: List[Insight]
    warnings: List[str] = Field(default_factory=list)

class HealthResponse(BaseModel):
    status: str
    version: str
    environment: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
