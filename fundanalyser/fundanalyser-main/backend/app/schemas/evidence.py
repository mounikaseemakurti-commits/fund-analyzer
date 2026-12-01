from datetime import date, datetime, timezone
from typing import Any, Optional
from pydantic import BaseModel, Field

class Evidence(BaseModel):
    evidence_id: str = Field(..., description="Unique evidence ID")
    source: str = Field(..., description="Data source name (e.g. MFAPI, AMFI, SEBI_DISCLOSURE, CALCULATED)")
    source_reference: str = Field(..., description="Endpoint URL, file reference, or calculation method")
    retrieved_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    data_date: Optional[date] = Field(None, description="Date of underlying data point")
    field: str = Field(..., description="Field or metric name being supported")
    value: Any = Field(..., description="Calculated value or observed data point")
    transformation: Optional[str] = Field(None, description="Formula or transformation applied")
    confidence: float = Field(default=1.0, ge=0.0, le=1.0, description="Confidence score 0.0 to 1.0")
