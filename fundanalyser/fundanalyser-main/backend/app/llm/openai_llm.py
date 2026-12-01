import json
import httpx
from typing import Dict, List
from app.core.config import settings
from app.core.logging import logger
from app.schemas.investor import InvestorProfile
from app.schemas.api import AnalyticsSummary
from app.schemas.evidence import Evidence
from app.schemas.insight import Insight, InsightPriorityEnum, InsightCategoryEnum
from app.llm.base import LLMInterface
from app.llm.mock_llm import MockLLMProvider

class OpenAIProvider(LLMInterface):
    def __init__(self, api_key: str = settings.OPENAI_API_KEY, model: str = settings.LLM_MODEL_NAME):
        self.api_key = api_key
        self.model = model
        self.mock_fallback = MockLLMProvider()

    async def generate_insights(
        self,
        investor_profile: InvestorProfile,
        analytics: AnalyticsSummary,
        evidence_dict: Dict[str, Evidence]
    ) -> List[Insight]:
        if not self.api_key:
            logger.info("OPENAI_API_KEY not set. Using MockLLMProvider fallback.")
            return await self.mock_fallback.generate_insights(investor_profile, analytics, evidence_dict)

        prompt = f"""
You are an expert Indian Mutual Fund Portfolio Analyst.
Your task is to analyze the following verified portfolio metrics and generate 3 to 5 high-value, evidence-backed insights.

STRICT REQUIREMENTS:
1. DO NOT calculate any math or fabricate numbers.
2. Every finding MUST reference the provided evidence.
3. Return ONLY a JSON array of Insight objects matching this schema:
[
  {{
    "insight_id": "ins_1",
    "priority": "HIGH|MEDIUM|LOW",
    "category": "ALLOCATION|CONCENTRATION|OVERLAP|RISK_PERFORMANCE|SUITABILITY|ANOMALY",
    "title": "Short headline",
    "finding": "Observed fact from analytics",
    "why_it_matters": "Impact on investor goals",
    "evidence": [ /* Copy exact evidence objects from input */ ],
    "confidence": 0.9,
    "limitations": ["Data limitation if any"],
    "suggested_action": "Actionable advice"
  }}
]

INPUT INVESTOR PROFILE:
{investor_profile.model_dump_json()}

INPUT ANALYTICS SUMMARY:
{analytics.model_dump_json()}

INPUT EVIDENCE DICTIONARY:
{[ev.model_dump_json() for ev in evidence_dict.values()]}
"""

        try:
            async with httpx.AsyncClient(timeout=settings.LLM_TIMEOUT_SECONDS) as client:
                resp = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
                    json={
                        "model": self.model,
                        "messages": [
                            {"role": "system", "content": "You are a precise financial intelligence assistant. Respond ONLY in valid JSON."},
                            {"role": "user", "content": prompt}
                        ],
                        "temperature": 0.2,
                        "response_format": {"type": "json_object"}
                    }
                )
                if resp.status_code == 200:
                    res_json = resp.json()
                    content = res_json["choices"][0]["message"]["content"]
                    parsed = json.loads(content)
                    items = parsed.get("insights", parsed) if isinstance(parsed, dict) else parsed
                    
                    insights = []
                    for item in items:
                        try:
                            insights.append(Insight.model_validate(item))
                        except Exception:
                            continue
                    if insights:
                        return insights
        except Exception as e:
            logger.warning(f"OpenAI call failed ({str(e)}). Falling back to MockLLMProvider.")

        return await self.mock_fallback.generate_insights(investor_profile, analytics, evidence_dict)
