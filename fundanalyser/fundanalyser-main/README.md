# RupeeStop Mutual Fund Portfolio Intelligence System

[![Python Backend Tests](https://img.shields.io/badge/pytest-13%20passed-emerald)](backend/tests/)
[![Evaluation Suite](https://img.shields.io/badge/evaluation-15%2F15%20passed%20(100%25)-cyan)](evaluation/)
[![Frontend Build](https://img.shields.io/badge/frontend-Vite%20%2B%20React%20%2B%20Tailwind-blue)](frontend/)

A production-grade prototype system that takes an **Investor Profile** and a **Mutual Fund Portfolio** to produce **relevant, prioritized, actionable, personalized, and evidence-backed portfolio insights**.

---

## 1. Problem Statement
Investors in Indian mutual funds frequently accumulate portfolios across multiple AMCs and schemes without clear visibility into:
- Total asset class and category allocation breakdowns.
- Hidden stock overlap across different mutual fund schemes (e.g., holding duplicate positions in HDFC Bank or Reliance across Flexi Cap and Large Cap funds).
- Unintentional risk concentration (Herfindahl Index $> 2500$).
- Mismatch between investor risk profile/horizon and actual portfolio composition.

This system answers:
> **"What are the most important things this investor should know about their mutual fund portfolio, and why?"**

---

## 2. Core Architectural Principle

```
Investor Profile + Mutual Fund Portfolio
                   │
                   ▼
         Input Validation Layer
                   │
                   ▼
     Fund Data Retrieval Layer (MFAPI / AMFI API + Enriched Stock Database)
                   │
                   ▼
        Data Normalization Engine
                   │
                   ▼
   Deterministic Financial Analytics (Allocation, HHI Concentration, Stock Overlap Matrix, Risk/Return, Suitability)
                   │
                   ▼
      Evidence & Provenance Layer
                   │
                   ▼
     LLM Intelligence Layer (Synthesizes Verified Evidence into Explanations)
                   │
                   ▼
    Insight Schema & Evidence Validation
                   │
                   ▼
    Insight Prioritization & Ranking Engine
                   │
                   ▼
       Structured Response (API & UI Dashboard)
```

> **Strict Separation**: All financial math, allocations, stock overlap matrices, HHI concentration indexes, and suitability flags are computed **100% deterministically in Python (Pandas/NumPy)**. The LLM is **NEVER** used for calculations and is **NEVER** allowed to invent financial facts.

---

## 3. Technology Stack

- **Backend**: Python 3.14, FastAPI, Pydantic v2, Pandas, NumPy, HTTPX, Pytest.
- **Frontend**: React 18, Vite, Tailwind CSS, Lucide Icons.
- **AI/LLM Layer**: Abstraction layer supporting OpenAI (`gpt-4o-mini`), Gemini, or an offline rule-backed `MockLLMProvider`.
- **Data Ingestion**: Live AMFI mirror REST API (`api.mfapi.in`), SEBI monthly disclosure stock holdings database, and `MockDataProvider`.

---

## 4. Key Features

1. **Deterministic Analytics Engine**:
   - **Asset & Category Allocation**: Computes exact percentages across Equity, Debt, Hybrid, Liquid, and SEBI subcategories.
   - **Herfindahl-Hirschman Index (HHI)**: Quantifies single fund and category weight concentration.
   - **Fund Stock Overlap Matrix**: Pairwise Jaccard and Weighted Stock Overlap percentage across underlying security holdings.
   - **Investor Suitability Engine**: Compares equity allocation and fund risk against age, risk tolerance, and investment horizon.
   - **Portfolio Anomaly Detector**: Flags single fund dominance ($> 40\%$), high expense drag ($> 1.8\%$), and excess fund count ($> 10$).

2. **Immutable Evidence & Provenance**:
   - Every insight links directly to verifiable `Evidence` records detailing field names, calculation formulas, timestamps, and confidence scores.

3. **Prioritized, Actionable Insights**:
   - Ranked deterministically by priority (`HIGH`, `MEDIUM`, `LOW`), confidence, and financial impact.

4. **Interactive Dark-Mode Dashboard**:
   - Instant synthetic demo portfolio loader (5 presets), asset allocation bars, interactive overlap matrix with stock disclosures, and expandable evidence drawers.

---

## 5. Setup & Local Installation

### Prerequisites
- Python 3.10+
- Node.js 18+ and npm

### Backend Setup
```bash
# Navigate to backend directory
cd backend

# Install dependencies
pip install -r requirements.txt

# Start FastAPI dev server (runs at http://127.0.0.1:8000)
python run.py
```

### Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start Vite dev server (runs at http://localhost:5173)
npm run dev
```

---

## 6. Environment Variables (`.env`)

Copy `.env.example` to `.env`:
```env
ENV=development
LLM_PROVIDER=mock   # Options: mock, openai, gemini
OPENAI_API_KEY=     # Optional: Add key to use OpenAI
GEMINI_API_KEY=     # Optional: Add key to use Gemini
MFAPI_BASE_URL=https://api.mfapi.in/mf
```

---

## 7. Testing & System Evaluation

### Run Backend Unit & Integration Tests
```bash
pytest backend/tests/
```

### Run 15-Scenario Evaluation Benchmark Suite
```bash
python scripts/run_evaluation.py
```

### Evaluation Benchmark Results
- **Success Rate**: 100.0% (15 / 15 test cases passed)
- **Schema Validity**: 100.0%
- **Evidence Coverage**: 100.0%
- **Unsupported Claim Rate**: 0.0%
- **Average Processing Latency**: < 1.0 ms (mock pipeline) / < 1.5s (live network)

---

## 8. Documentation Index

- [`docs/IMPLEMENTATION_PLAN.md`](docs/IMPLEMENTATION_PLAN.md): Problem scope and 18-phase development roadmap.
- [`docs/DATA_RESEARCH.md`](docs/DATA_RESEARCH.md): Evaluation of AMFI/MFAPI and SEBI disclosure data sources.
- [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md): Strongly-typed data schemas and model definitions.
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): System architecture and layer interaction workflows.
- [`docs/DATA_PIPELINE.md`](docs/DATA_PIPELINE.md): Data ingestion, normalization, and caching pipeline.
- [`docs/ANALYTICS.md`](docs/ANALYTICS.md): Mathematical formulas for HHI, Jaccard/weighted overlap, CAGR, Volatility, and Sharpe ratio.
- [`docs/EVIDENCE_SYSTEM.md`](docs/EVIDENCE_SYSTEM.md): Provenance tracking and claim verification specifications.
- [`docs/LLM_DESIGN.md`](docs/LLM_DESIGN.md): LLM prompt engineering, structured JSON schemas, and fallback logic.
- [`docs/RELIABILITY.md`](docs/RELIABILITY.md): Error handling matrix, retries, and fallback behaviors.
- [`docs/EVALUATION.md`](docs/EVALUATION.md): 15-scenario evaluation benchmark matrix.
- [`docs/FINAL_AUDIT.md`](docs/FINAL_AUDIT.md): Requirement traceability audit (100% PASS).
- [`docs/CRITICAL_REVIEW.md`](docs/CRITICAL_REVIEW.md): Skeptical Senior AI Engineer code review and resolution log.
