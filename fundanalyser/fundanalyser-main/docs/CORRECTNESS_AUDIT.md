# RupeeStop System Correctness & Consistency Audit

## 1. Overview
This document presents a comprehensive correctness and consistency audit of the **Mutual Fund Portfolio Intelligence System**, tracing the complete pipeline from User Input to Final Insight Generation.

---

## 2. Identified Inconsistencies & Correctness Issues

### Issue 1: Contradictory Investor Suitability Insights
- **Severity**: HIGH
- **Root Cause**: In `backend/app/llm/mock_llm.py`, the condition for emitting a "Portfolio Risk Profile Mismatch" insight was `if not suitability.is_suitable or suitability.equity_weight_pct > 80.0`. For an AGGRESSIVE investor holding 85% equity, `suitability.is_suitable` was `True` ("Portfolio alignment is suitable"), but `equity_weight_pct > 80.0` evaluated to `True`, causing the LLM layer to generate a contradictory insight claiming a "Risk Profile Mismatch".
- **Affected Module**: `backend/app/llm/mock_llm.py`, `backend/app/llm/openai_llm.py`, `backend/app/llm/grok_llm.py`
- **Fix Required**: Restrict suitability mismatch insight generation strictly to cases where `suitability.is_suitable` is `False`.

---

### Issue 2: Incomplete Moderate & Conservative Suitability Threshold Checks
- **Severity**: HIGH
- **Root Cause**: `check_investor_suitability()` in `backend/app/analytics/suitability.py` only checked `equity_pct > max_equity_pct` for `CONSERVATIVE` investors, omitting the check for `MODERATE` investors holding $> 75\%$ equity.
- **Affected Module**: `backend/app/analytics/suitability.py`
- **Fix Required**: Evaluate `equity_pct > max_equity_pct` for both `CONSERVATIVE` (max 40%) and `MODERATE` (max 75%) risk profiles.

---

### Issue 3: Discrepancy in Market Value Calculation for Zero-Valued Holdings
- **Severity**: MEDIUM
- **Root Cause**: In `backend/app/analytics/allocation.py` and `backend/app/api/v1/endpoints/portfolio.py`, current value fallback logic used `h.current_value if h.current_value is not None and h.current_value > 0 else h.invested_amount`. If a fund's market value dropped to zero (`current_value = 0.0`), `0.0 > 0` evaluated to `False`, forcing the system to fall back to `invested_amount`.
- **Affected Module**: `backend/app/analytics/allocation.py`, `backend/app/api/v1/endpoints/portfolio.py`
- **Fix Required**: Change condition to `h.current_value if h.current_value is not None else h.invested_amount`.

---

### Issue 4: Scheme Key Resolution Mismatch Across Data Providers
- **Severity**: HIGH
- **Root Cause**: `PipelineService.resolve_portfolio_funds()` indexed `fund_map` using `h.scheme_id or h.scheme_name`. If a user passed a custom scheme name without a numeric scheme ID, or if provider scheme names differed slightly from input names, analytics modules failed to resolve `Fund` metadata.
- **Affected Module**: `backend/app/services/pipeline_service.py`, `backend/app/analytics/allocation.py`, `backend/app/analytics/overlap.py`
- **Fix Required**: Index `fund_map` by both `scheme_id` and `scheme_name` (and normalized scheme name aliases) to ensure 100% lookup matching across all pipeline stages.

---

### Issue 5: Hardcoded Thresholds Scattered Across Analytics Modules
- **Severity**: MEDIUM
- **Root Cause**: Financial thresholds (Risk-free rate = 6.5%, High Expense Ratio = 1.8%, Single Fund Dominance = 40%, High Overlap = 20.0%, HHI boundary = 2500) were hardcoded in separate python files.
- **Affected Module**: `backend/app/analytics/performance.py`, `backend/app/analytics/anomalies.py`, `backend/app/analytics/overlap.py`, `backend/app/analytics/concentration.py`
- **Fix Required**: Extract all thresholds into a centralized configuration module `backend/app/core/thresholds.py` with documented financial assumptions.

---

### Issue 6: Static / Arbitrary Confidence Scores in LLM Layer
- **Severity**: MEDIUM
- **Root Cause**: `mock_llm.py` assigned static hardcoded confidence values (`0.95`, `0.90`, `0.88`) to insights regardless of underlying data freshness or NAV history length.
- **Affected Module**: `backend/app/llm/mock_llm.py`, `backend/app/evidence/engine.py`
- **Fix Required**: Dynamically compute insight confidence based on underlying evidence confidence, data freshness, and calculation precision.

---

### Issue 7: Duplicate Insight Generation for Single Fund Dominance & Concentration
- **Severity**: MEDIUM
- **Root Cause**: When a single fund commanded $>40\%$ portfolio weight, both the Concentration Engine (HHI) and the Anomaly Engine generated separate insights highlighting the exact same finding.
- **Affected Module**: `backend/app/llm/engine.py`, `backend/app/llm/mock_llm.py`
- **Fix Required**: Deduplicate insights in `LLMEngine` to merge redundant findings under the higher-priority category.

---

## 3. Plan for Remediation
1. Implement `backend/app/core/thresholds.py`.
2. Update `backend/app/analytics/suitability.py` to fix moderate profile equity checks.
3. Update `backend/app/llm/mock_llm.py`, `openai_llm.py`, `grok_llm.py`, `gemini_llm.py` to eliminate contradictory suitability claims.
4. Update `backend/app/analytics/allocation.py` and `backend/app/api/v1/endpoints/portfolio.py` to fix zero market value handling.
5. Update `backend/app/services/pipeline_service.py` to ensure robust dual-key indexing.
6. Implement dynamic confidence calculation and insight deduplication in `backend/app/llm/engine.py`.
7. Re-run `pytest backend/tests/` and `python scripts/run_evaluation.py` to verify full correctness.
