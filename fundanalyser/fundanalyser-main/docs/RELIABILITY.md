# System Reliability & Failure Handling Architecture

## 1. Reliability Principles
1. **Prefer Explicit Ignorance over Plausible Hallucination**: The system will state `"Insufficient evidence to calculate this metric"` rather than fabricating a plausible value.
2. **Zero Unhandled Exceptions**: All API routes and external provider interfaces are wrapped in error classification boundaries.
3. **Graceful Fallbacks**: Every network call (MFAPI, OpenAI, Gemini) has a verified offline local fallback.

---

## 2. Failure Handling Matrix

| Component | Failure Condition | Detection Mechanism | System Response | User-Visible Output |
| :--- | :--- | :--- | :--- | :--- |
| **Input Validation** | Negative amounts, missing fields | Pydantic `ValidationError` | Returns `HTTP 422 Unprocessable Entity` | Clear field validation error message. |
| **MFAPI Provider** | Network timeout / 5xx error | `httpx.TimeoutException` | Swaps automatically to `MockDataProvider`. | Logged silently; analysis proceeds seamlessly. |
| **NAV History** | Scheme missing historical NAVs | Empty list returned | Skips CAGR/Volatility calculation; flags insufficient history. | Metric value = `None`, message: `"Insufficient NAV history"`. |
| **Stock Holdings**| Unlisted scheme holdings | Holdings list empty | Skips security-level overlap for scheme. | Overlap message: `"Insufficient security-level data"`. |
| **LLM Provider** | API failure / malformed JSON | Schema validation error | Retries once; falls back to `MockLLMProvider`. | Clean, structured evidence-backed insights returned. |

---

## 3. Structured Logging & Traceability
Every incoming REST request generates a unique `request_id` (e.g. `req_a1b2c3d4`). All logs across validation, data ingestion, analytics execution, and LLM synthesis carry `[request_id]` prefix for complete auditability.
