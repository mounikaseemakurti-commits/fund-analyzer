# RupeeStop Mutual Fund Portfolio Intelligence System — Implementation Plan

## 1. Problem Definition
Investors in Indian mutual funds frequently accumulate portfolios across multiple AMCs, schemes, asset classes, and categories without clear visibility into:
- Total asset and equity category allocations.
- Overlapping stock holdings across different mutual fund schemes.
- Unintentional risk concentration (HHI in specific funds, categories, or stocks).
- Mismatch between investor risk profile/horizon and actual portfolio composition.

The **Mutual Fund Portfolio Intelligence System** solves this by accepting an Investor Profile and Portfolio, executing deterministic financial analytics, retrieving validated fund characteristics and holdings, constructing explicit evidence provenance, and generating prioritized, evidence-backed insights using a structured LLM intelligence layer.

---

## 2. Scope
- **In Scope**:
  - Investor profile validation & parsing.
  - Fund lookup and historical NAV analysis via real-time AMFI/MFAPI data.
  - Enriched security-level stock holding database for top Indian equity mutual funds.
  - Deterministic calculations: allocation, HHI concentration, matrix stock overlap, CAGR, annual volatility, Sharpe ratio, max drawdown, risk suitability, portfolio anomalies.
  - Immutable evidence generation with source provenance & metric timestamps.
  - LLM intelligence layer (structured output synthesis with fallbacks).
  - Validation preventing unsupported LLM claims or missing evidence.
  - Prioritized output ranking (HIGH, MEDIUM, LOW).
  - FastAPI backend with REST endpoints & OpenAPI docs.
  - Responsive React/Vite/Tailwind frontend dashboard with interactive charts, matrix overlap heatmaps, and evidence drawers.
  - Evaluation suite testing 15 distinct test cases (edge cases, failures, missing data).
  - 5 synthetic demo portfolios.
  - Comprehensive documentation & technical audits (`FINAL_AUDIT.md`, `CRITICAL_REVIEW.md`).

- **Out of Scope**:
  - Actual order execution / trade execution.
  - Broking / Depository Participant (DP) account integrations.
  - Automated taxation / tax-loss harvesting execution.

---

## 3. Functional Requirements
1. **Input Validation**: Rejects negative investments, impossible ages, invalid horizons, malformed scheme codes.
2. **Fund Data Retrieval**: Retrieves scheme details and NAV series from AMFI/MFAPI; falls back gracefully to offline cache/mock data if network fails.
3. **Data Normalization**: Standardizes AMC names, categories, scheme codes, dates into typed structures.
4. **Analytics Execution**: Calculates portfolio metrics deterministically without LLM math.
5. **Evidence Generation**: Links every calculated metric to source, data date, calculation formula, and confidence.
6. **LLM Synthesis**: Produces personalized explanations without generating fabricated metrics or unverified predictions.
7. **Insight Validation**: Filters out any LLM insight lacking backing evidence or violating schemas.
8. **Insight Prioritization**: Orders insights based on severity score and investor impact.

---

## 4. Non-Functional Requirements
1. **Reliability**: Zero crashes on missing fund data or API timeouts; defaults to "Insufficient evidence to calculate metric."
2. **Correctness**: 100% accurate financial math backed by automated unit tests.
3. **Explainability**: Every UI insight allows the user to inspect the underlying calculation, source data, and formula.
4. **Latency**: Complete end-to-end analysis response in < 2.5 seconds (with caching/mock LLM fallback) or < 5 seconds with live LLM calls.
5. **Security**: Environment variable configuration for secrets; no hardcoded API keys.

---

## 5. Task Classification Matrix

| Task Component | Classification | Rules / Constraints |
| :--- | :--- | :--- |
| **Input Validation** | 1. Deterministic | Rejects malformed values before API processing. |
| **MFAPI/AMFI NAV Fetch** | 3. External-data dependent | Retrieves live NAV history & scheme metadata. |
| **Enriched Stock Holding Fetch** | 3. External-data dependent | Fetches stock weights for overlap calculations. |
| **Asset / Category Allocation** | 1. Deterministic | Computes asset & scheme weight percentages. |
| **Concentration (HHI)** | 1. Deterministic | Herfindahl-Hirschman Index for fund & category weight. |
| **Stock Overlap Matrix** | 1. Deterministic | Calculates Jaccard & weighted stock overlap between fund pairs. |
| **CAGR / Volatility / Sharpe / Drawdown** | 1. Deterministic | Python numpy/pandas financial formulas on NAV data. |
| **Investor Suitability Engine** | 1. Deterministic | Rule-based matrix comparing risk tolerance & horizon. |
| **Portfolio Anomaly Detection** | 1. Deterministic | Checks for single fund dominance, extreme expense ratios. |
| **Evidence Generation** | 1. Deterministic | Immutable evidence records with field provenance. |
| **LLM Reasoning & Synthesis** | 2. LLM-based | Formats evidence into natural language insights. |
| **Insight Validation** | 1. Deterministic | Strips invalid LLM responses or unbacked claims. |
| **Insight Prioritization** | 1. Deterministic | Sorts insights by severity score & investor goal alignment. |
| **Missing Data Guard** | 4. Skip when evidence is insufficient | Returns "Insufficient evidence to calculate metric" when inputs are missing. |

---

## 6. System Architecture Overview

```
Investor Profile + Mutual Fund Portfolio
               │
               ▼
     Input Validation Layer
               │
               ▼
   Portfolio Data Retrieval Layer (MFAPI + Enriched Stock Holdings)
               │
               ▼
   Data Normalization & Provenance Engine
               │
               ▼
   Deterministic Analytics Engine (Allocation, Concentration, Overlap, Risk, Suitability)
               │
               ▼
     Evidence Provenance Layer
               │
               ▼
   LLM Intelligence Layer (Structured Insights Generation)
               │
               ▼
   Insight Schema & Evidence Validation
               │
               ▼
   Insight Prioritization & Ranking Engine
               │
               ▼
    Structured Final API & UI Response
```

---

## 7. Plan for Verification & Evaluation
- **Unit Tests**: Coverage across all analytics formulas, Pydantic model validations, evidence linking, and fallback providers.
- **Evaluation Runner**: Automated script running 15 evaluation test cases evaluating deterministic accuracy, evidence linkage (100%), and zero unsupported claim rate.
- **Audits**: `FINAL_AUDIT.md` verifying requirement compliance and `CRITICAL_REVIEW.md` addressing potential failure modes.
