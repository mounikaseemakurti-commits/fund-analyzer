from datetime import date, datetime, timezone
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator
from app.schemas.investor import InvestorProfile

class PortfolioHolding(BaseModel):
    scheme_name: str = Field(..., min_length=2, description="Formal name of the mutual fund scheme")
    scheme_id: Optional[str] = Field(None, description="AMFI Scheme code or ID if available")
    invested_amount: float = Field(..., gt=0.0, description="Amount invested in INR")
    units: Optional[float] = Field(None, gt=0.0, description="Number of units held")
    current_value: Optional[float] = Field(None, ge=0.0, description="Current market value in INR")
    purchase_date: Optional[date] = Field(None, description="Date of initial investment")

    @field_validator("invested_amount")
    @classmethod
    def validate_amount(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("Invested amount must be greater than zero.")
        return v

class Portfolio(BaseModel):
    portfolio_id: str = Field(default="port_default", description="Portfolio identifier")
    investor_profile: InvestorProfile
    holdings: List[PortfolioHolding] = Field(..., min_length=1, description="List of holdings in portfolio")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @field_validator("holdings")
    @classmethod
    def validate_holdings_non_empty(cls, v: List[PortfolioHolding]) -> List[PortfolioHolding]:
        if not v:
            raise ValueError("Portfolio must contain at least one valid mutual fund holding.")
        return v
