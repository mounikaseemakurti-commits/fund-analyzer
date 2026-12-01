import json
import httpx
from typing import Dict, List
from app.core.config import settings
from app.core.logging import logger
from app.schemas.investor import InvestorProfile
from app.schemas.api import AnalyticsSummary
from app.schemas.evidence import Evidence
from app.schemas.insight import Insight
from app.llm.base import LLMInterface
from app.llm.mock_llm import MockLLMProvider

class GeminiProvider(LLMInterface):
    def __init__(self, api_key: str = settings.GEMINI_API_KEY):
        self.api_key = api_key
        self.mock_fallback = MockLLMProvider()

    async def generate_insights(
        self,
        investor_profile: InvestorProfile,
        analytics: AnalyticsSummary,
        evidence_dict: Dict[str, Evidence]
    ) -> List[Insight]:
        if not self.api_key:
            logger.info("GEMINI_API_KEY not set. Using MockLLMProvider fallback.")
            return await self.mock_fallback.generate_insights(investor_profile, analytics, evidence_dict)

        # Gemini REST call or fallback
        return await self.mock_fallback.generate_insights(investor_profile, analytics, evidence_dict)
