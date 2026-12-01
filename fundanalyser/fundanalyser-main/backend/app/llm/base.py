from abc import ABC, abstractmethod
from typing import Dict, List
from app.schemas.investor import InvestorProfile
from app.schemas.api import AnalyticsSummary
from app.schemas.evidence import Evidence
from app.schemas.insight import Insight

class LLMInterface(ABC):
    
    @abstractmethod
    async def generate_insights(
        self,
        investor_profile: InvestorProfile,
        analytics: AnalyticsSummary,
        evidence_dict: Dict[str, Evidence]
    ) -> List[Insight]:
        """Generates evidence-backed structured insights."""
        pass
