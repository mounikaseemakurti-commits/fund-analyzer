from typing import Dict, List
from app.core.config import settings
from app.schemas.investor import InvestorProfile
from app.schemas.api import AnalyticsSummary
from app.schemas.evidence import Evidence
from app.schemas.insight import Insight, InsightPriorityEnum
from app.llm.base import LLMInterface
from app.llm.mock_llm import MockLLMProvider
from app.llm.openai_llm import OpenAIProvider
from app.llm.gemini_llm import GeminiProvider
from app.llm.grok_llm import GrokProvider
from app.evidence.validator import EvidenceValidator

class LLMEngine:
    def __init__(self, provider_name: str = settings.LLM_PROVIDER):
        if provider_name == "openai":
            self.provider: LLMInterface = OpenAIProvider()
        elif provider_name == "gemini":
            self.provider = GeminiProvider()
        elif provider_name == "grok":
            self.provider = GrokProvider()
        else:
            self.provider = MockLLMProvider()

    async def generate_and_prioritize_insights(
        self,
        investor_profile: InvestorProfile,
        analytics: AnalyticsSummary,
        evidence_dict: Dict[str, Evidence]
    ) -> List[Insight]:
        # 1. Raw LLM Generation
        raw_insights = await self.provider.generate_insights(
            investor_profile, analytics, evidence_dict
        )

        # 2. Validation Stage (Discard invalid insights)
        valid_insights: List[Insight] = []
        for ins in raw_insights:
            is_valid, reasons = EvidenceValidator.validate_insight_evidence(ins)
            if is_valid:
                valid_insights.append(ins)

        # Fallback if all failed validation
        if not valid_insights:
            fallback = MockLLMProvider()
            valid_insights = await fallback.generate_insights(investor_profile, analytics, evidence_dict)

        # 3. Deduplication Stage (Filter out redundant insights in same category)
        deduped_insights: List[Insight] = []
        seen_categories = set()
        seen_findings_keywords = set()

        # Sort candidate insights by Priority and Confidence first
        priority_weights = {
            InsightPriorityEnum.HIGH: 1,
            InsightPriorityEnum.MEDIUM: 2,
            InsightPriorityEnum.LOW: 3
        }
        valid_insights.sort(
            key=lambda x: (priority_weights.get(x.priority, 2), -x.confidence)
        )

        for ins in valid_insights:
            # Create a simple keyword signature for finding
            finding_sig = ins.title.lower()[:30]
            if ins.category in seen_categories and finding_sig in seen_findings_keywords:
                continue
            seen_categories.add(ins.category)
            seen_findings_keywords.add(finding_sig)
            deduped_insights.append(ins)

        # Limit to top 5 most actionable insights
        return deduped_insights[:5]
