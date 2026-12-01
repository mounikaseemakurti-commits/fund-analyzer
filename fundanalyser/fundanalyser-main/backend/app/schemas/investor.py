from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, field_validator

class RiskProfileEnum(str, Enum):
    CONSERVATIVE = "CONSERVATIVE"
    MODERATE = "MODERATE"
    AGGRESSIVE = "AGGRESSIVE"

class InvestmentGoalEnum(str, Enum):
    WEALTH_CREATION = "WEALTH_CREATION"
    RETIREMENT = "RETIREMENT"
    CAPITAL_PRESERVATION = "CAPITAL_PRESERVATION"
    TAX_SAVING = "TAX_SAVING"
    SHORT_TERM_SAFETY = "SHORT_TERM_SAFETY"

class InvestorProfile(BaseModel):
    investor_id: str = Field(default="inv_default", description="Unique investor profile ID")
    age: int = Field(..., ge=18, le=100, description="Investor age in years (18 to 100)")
    risk_profile: RiskProfileEnum = Field(..., description="Self-declared risk profile")
    investment_goal: InvestmentGoalEnum = Field(..., description="Primary investment goal")
    investment_horizon_years: int = Field(..., ge=1, le=50, description="Investment horizon in years (1 to 50)")
    monthly_income: Optional[float] = Field(None, ge=0.0, description="Optional monthly income in INR")
    liquidity_needs: Optional[str] = Field("MEDIUM", description="Liquidity requirement: LOW, MEDIUM, HIGH")

    @field_validator("age")
    @classmethod
    def validate_age(cls, v: int) -> int:
        if v < 18 or v > 100:
            raise ValueError("Age must be between 18 and 100 years.")
        return v
