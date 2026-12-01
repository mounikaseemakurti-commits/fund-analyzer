from datetime import date
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field

class AssetCategoryEnum(str, Enum):
    EQUITY = "EQUITY"
    DEBT = "DEBT"
    HYBRID = "HYBRID"
    COMMODITY = "COMMODITY"
    LIQUID = "LIQUID"
    OTHER = "OTHER"

class FundHolding(BaseModel):
    fund_id: str = Field(..., description="Target scheme ID")
    security_name: str = Field(..., description="Company/Stock/Bond Name")
    weight_percentage: float = Field(..., gt=0.0, le=100.0, description="Weight percentage in scheme portfolio")
    sector: Optional[str] = Field(None, description="Industry sector")

class Fund(BaseModel):
    scheme_id: str = Field(..., description="AMFI Scheme code or ID")
    scheme_name: str = Field(..., description="Formal scheme name")
    amc_name: str = Field(..., description="Asset Management Company (Fund House)")
    category: AssetCategoryEnum = Field(..., description="High-level asset class")
    subcategory: str = Field(..., description="SEBI category, e.g. Flexi Cap, Small Cap, Short Duration")
    nav: float = Field(..., gt=0.0, description="Latest Net Asset Value")
    nav_date: Optional[date] = Field(None, description="Date of latest NAV")
    benchmark: Optional[str] = Field(None, description="Benchmark index")
    expense_ratio: Optional[float] = Field(None, ge=0.0, le=5.0, description="Annual Expense Ratio %")
    aum_crores: Optional[float] = Field(None, ge=0.0, description="Asset Under Management in INR Crores")
    risk_rating: Optional[str] = Field(None, description="SEBI Riskometer level: Low, Moderate, High, Very High")
    holdings: List[FundHolding] = Field(default_factory=list, description="Underlying security holdings")
