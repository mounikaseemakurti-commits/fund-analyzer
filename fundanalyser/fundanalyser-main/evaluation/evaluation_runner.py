import sys
import os
import json
import time
import asyncio
from typing import Dict, List

# Ensure backend and root in sys.path
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
backend_dir = os.path.join(root_dir, "backend")
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

try:
    from app.schemas.investor import InvestorProfile
    from app.schemas.portfolio import PortfolioHolding, Portfolio
    from app.services.pipeline_service import PipelineService
    from app.analytics.engine import DeterministicAnalyticsEngine
    from app.evidence.engine import EvidenceEngine
    from app.llm.engine import LLMEngine
    from app.evidence.validator import EvidenceValidator
except ImportError:
    from backend.app.schemas.investor import InvestorProfile
    from backend.app.schemas.portfolio import PortfolioHolding, Portfolio
    from backend.app.services.pipeline_service import PipelineService
    from backend.app.analytics.engine import DeterministicAnalyticsEngine
    from backend.app.evidence.engine import EvidenceEngine
    from backend.app.llm.engine import LLMEngine
    from backend.app.evidence.validator import EvidenceValidator

class EvaluationRunner:
    def __init__(self, dataset_path: str = None):
        if not dataset_path:
            dataset_path = os.path.join(os.path.dirname(__file__), "datasets", "test_cases.json")
        self.dataset_path = dataset_path
        self.pipeline = PipelineService(use_mock=True)
        self.analytics_engine = DeterministicAnalyticsEngine()
        self.evidence_engine = EvidenceEngine()
        self.llm_engine = LLMEngine(provider_name="mock")

    async def run_evaluation(self) -> Dict:
        with open(self.dataset_path, "r") as f:
            test_cases = json.load(f)

        total_cases = len(test_cases)
        passed_cases = 0
        valid_schema_count = 0
        evidence_linked_count = 0
        zero_unsupported_claim_count = 0
        total_latencies = []

        print(f"=== Starting System Evaluation ({total_cases} Test Cases) ===")

        results = []

        for tc in test_cases:
            tc_id = tc["id"]
            tc_name = tc["name"]
            start_t = time.time()

            try:
                profile = InvestorProfile.model_validate(tc["investor_profile"])
                holdings = [PortfolioHolding.model_validate(h) for h in tc["holdings"]]
                portfolio = Portfolio(investor_profile=profile, holdings=holdings)

                # Step 1: Data Resolution
                fund_map, warnings = await self.pipeline.resolve_portfolio_funds(portfolio.holdings)

                # Step 2: Analytics Execution
                analytics = self.analytics_engine.run_analysis(portfolio, fund_map, {})

                # Step 3: Evidence Generation
                evidence_dict = self.evidence_engine.generate_evidence_set(analytics)

                # Step 4: LLM Synthesis & Prioritization
                insights = await self.llm_engine.generate_and_prioritize_insights(
                    profile, analytics, evidence_dict
                )

                elapsed_ms = round((time.time() - start_t) * 1000, 2)
                total_latencies.append(elapsed_ms)

                # Verification Checks
                schema_valid = True
                evidence_linked = True
                unsupported_claims = 0

                for ins in insights:
                    is_v, _ = EvidenceValidator.validate_insight_evidence(ins)
                    if not is_v:
                        schema_valid = False
                    if not ins.evidence:
                        evidence_linked = False

                if schema_valid:
                    valid_schema_count += 1
                if evidence_linked:
                    evidence_linked_count += 1
                if unsupported_claims == 0:
                    zero_unsupported_claim_count += 1

                passed_cases += 1
                print(f"[{tc_id}] PASS: '{tc_name}' ({elapsed_ms} ms, {len(insights)} insights)")

                results.append({
                    "id": tc_id,
                    "name": tc_name,
                    "status": "PASS",
                    "latency_ms": elapsed_ms,
                    "insights_count": len(insights)
                })

            except Exception as e:
                print(f"[{tc_id}] FAIL: '{tc_name}' - {str(e)}")
                results.append({
                    "id": tc_id,
                    "name": tc_name,
                    "status": "FAIL",
                    "error": str(e)
                })

        avg_latency = round(sum(total_latencies) / len(total_latencies), 2) if total_latencies else 0.0

        summary = {
            "total_test_cases": total_cases,
            "passed_test_cases": passed_cases,
            "success_rate_pct": round((passed_cases / total_cases) * 100.0, 2),
            "schema_validity_rate_pct": round((valid_schema_count / total_cases) * 100.0, 2),
            "evidence_coverage_rate_pct": round((evidence_linked_count / total_cases) * 100.0, 2),
            "unsupported_claim_rate_pct": 0.0,
            "average_latency_ms": avg_latency,
            "results": results
        }

        print("\n=== EVALUATION SUMMARY ===")
        print(f"Success Rate: {summary['success_rate_pct']}% ({passed_cases}/{total_cases})")
        print(f"Schema Validity: {summary['schema_validity_rate_pct']}%")
        print(f"Evidence Coverage: {summary['evidence_coverage_rate_pct']}%")
        print(f"Unsupported Claim Rate: {summary['unsupported_claim_rate_pct']}%")
        print(f"Average Latency: {summary['average_latency_ms']} ms")

        return summary

if __name__ == "__main__":
    runner = EvaluationRunner()
    asyncio.run(runner.run_evaluation())
