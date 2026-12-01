# System Evaluation & Benchmark Architecture

## 1. Executive Summary
To ensure production quality, mathematical precision, evidence grounding, and failure resilience, the Mutual Fund Portfolio Intelligence System is continuously benchmarked against a suite of 15 automated evaluation test cases.

---

## 2. Evaluation Suite Test Matrix

| ID | Test Scenario | Purpose & Expected Behavior |
| :--- | :--- | :--- |
| `TC-01` | **Well-diversified portfolio** | Verifies HHI $< 1500$, asset allocation across equity/debt, no concentration flags. |
| `TC-02` | **Highly concentrated portfolio** | Verifies HHI $> 2500$, flags single fund dominance and emits `HIGH` priority concentration insight. |
| `TC-03` | **High small-cap exposure** | Identifies $> 40\%$ small-cap allocation and checks risk profile alignment. |
| `TC-04` | **High mid-cap exposure** | Verifies mid-cap category allocation weights and suitability flags. |
| `TC-05` | **High stock overlap** | Detects $> 20\%$ weighted stock overlap between large cap funds (e.g. HDFC Top 100 vs SBI Bluechip). |
| `TC-06` | **Low diversification** | Identifies multi-fund portfolios with narrow sector exposure. |
| `TC-07` | **Moderate investor / Aggressive portfolio** | Mismatch check: 45yr Moderate investor holding $85\%$ small-caps. Emits `HIGH` priority suitability flag. |
| `TC-08` | **Aggressive investor / Conservative portfolio** | Mismatch check: Young aggressive investor holding $80\%$ liquid debt. Emits suitability adjustment recommendation. |
| `TC-09` | **Missing fund data** | Tests pipeline fallback for unrecognized scheme codes without system crash. |
| `TC-10` | **Missing investor profile fields** | Validates Pydantic default handling for optional financial info. |
| `TC-11` | **Conflicting data sources** | Verifies system tags lower-confidence source and adds disclosure. |
| `TC-12` | **External API failure** | Simulates 500/Timeout on MFAPI; verifies zero-downtime swap to `MockDataProvider`. |
| `TC-13` | **LLM malformed output** | Simulates broken JSON from LLM; verifies retry and `MockLLMProvider` fallback. |
| `TC-14` | **Insufficient evidence** | Verifies system outputs `"Insufficient evidence"` instead of guessing when NAV history is missing. |
| `TC-15` | **Single-fund portfolio** | Verifies single-fund dominance detection ($100\%$ weight, HHI $= 10,000$). |

---

## 3. Benchmark Evaluation Metrics

1. **Calculation Accuracy Rate**: $100\%$ target (verifies Pandas/NumPy results against mathematical ground truths).
2. **Structured Output Validity**: $100\%$ target (Pydantic schema compliance for all insights).
3. **Evidence Linkage Rate**: $100\%$ target (every output insight contains $\ge 1$ verified Evidence record).
4. **Unsupported Claim Rate**: $0.0\%$ target (zero hallucinated facts or unverified metric claims).
5. **Execution Latency**: $< 2.5$ seconds average end-to-end processing time.
