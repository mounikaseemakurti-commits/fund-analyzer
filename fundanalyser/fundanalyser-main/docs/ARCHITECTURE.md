# System Architecture Document

## 1. Executive Summary
The Mutual Fund Portfolio Intelligence System is designed following a modular, layered architecture with a fundamental separation between:
1. **Deterministic Logic**: Data validation, financial analytics (allocation, HHI concentration, matrix stock overlap, risk indicators, suitability matching).
2. **External Data Retrieval**: Real-time AMFI/MFAPI data fetching with local enriched holding provider fallback.
3. **LLM Intelligence Layer**: Structured natural language synthesis using only pre-validated evidence.
4. **Evidence & Provenance Layer**: Verifiable mapping of every insight back to source metrics.

---

## 2. System Flow Diagram

```mermaid
graph TD
    User([Investor / User]) -->|Inputs Profile & Portfolio| ReactUI[React Frontend / Vite]
    ReactUI -->|POST /api/v1/portfolio/analyze| API[FastAPI Gateway]
    
    subgraph Core System Pipeline
        API --> InputVal[Input Validation Engine]
        InputVal -->|Validated Input| DataRetrieval[Portfolio Data Layer]
        
        subgraph Data & Normalization
            DataRetrieval -->|Scheme Code| MFAPI[MFAPI Provider - Live NAV]
            DataRetrieval -->|Holdings Lookup| EnrichedDB[Enriched Holdings Provider]
            DataRetrieval -->|Fallback| MockDB[Mock Data Provider]
            MFAPI --> NormEngine[Data Normalization Engine]
            EnrichedDB --> NormEngine
            MockDB --> NormEngine
        end
        
        NormEngine -->|Normalized Models| AnalyticsEngine[Deterministic Financial Analytics]
        
        subgraph Deterministic Analytics Engine
            AnalyticsEngine --> Allocation[Portfolio Allocation Engine]
            AnalyticsEngine --> Concentration[Concentration & HHI Engine]
            AnalyticsEngine --> Overlap[Stock Overlap Matrix Engine]
            AnalyticsEngine --> Performance[Risk & Return Engine]
            AnalyticsEngine --> Suitability[Investor Suitability Engine]
            AnalyticsEngine --> Anomalies[Portfolio Anomaly Detector]
        end
        
        Allocation --> EvidenceLayer[Evidence & Provenance System]
        Concentration --> EvidenceLayer
        Overlap --> EvidenceLayer
        Performance --> EvidenceLayer
        Suitability --> EvidenceLayer
        Anomalies --> EvidenceLayer
        
        EvidenceLayer -->|Verified Findings + Evidence| LLMEngine[LLM Intelligence Layer]
        
        subgraph LLM Intelligence & Validation
            LLMEngine -->|Prompt + Constraints| ProviderAbstraction[OpenAI / Gemini / Mock LLM]
            ProviderAbstraction -->|Structured Output| InsightVal[Insight Schema & Claim Validator]
            InsightVal -->|Validated Insights| Prioritization[Insight Prioritization Engine]
        end
        
        Prioritization -->|Structured JSON Response| API
    end
    
    API -->|PortfolioAnalysisResponse| ReactUI
```

---

## 3. Detailed Component Breakdown

### 3.1 React Frontend
- **Technology**: React 18, Vite, Tailwind CSS, Recharts / Lucide icons.
- **Role**: Renders modern interactive UI, portfolio input forms, instant synthetic demo portfolio loader, allocation charts, interactive stock overlap matrix, risk suitability indicators, and evidence drawers for each insight.

### 3.2 FastAPI REST Gateway
- **Technology**: Python 3.14, FastAPI, Async HTTPX.
- **Role**: Endpoints `POST /api/v1/portfolio/analyze`, `GET /api/v1/health`, `GET /api/v1/funds/{scheme_id}`, `POST /api/v1/analytics/portfolio`. Handles CORS, request logging, error middleware.

### 3.3 Input Validation Layer
- **Technology**: Pydantic v2.
- **Role**: Strictly validates user profile inputs, investment amounts, scheme formats, and investment horizons. Rejects negative values or invalid parameters immediately.

### 3.4 Portfolio Data Layer & Data Providers
- **Technology**: HTTPX, Pydantic, JSON files.
- **Role**: Implements provider interfaces (`MFAPIProvider`, `EnrichedHoldingProvider`, `MockDataProvider`). Standardizes external schemas into uniform Pydantic domain models with source metadata.

### 3.5 Deterministic Analytics Engine
- **Technology**: Pandas, NumPy, Python Math.
- **Role**: Computes:
  - **Asset Allocation**: Weight % across Equity, Debt, Hybrid, Commodity, Liquid.
  - **Category Allocation**: Weight % across Large Cap, Mid Cap, Small Cap, Flexi Cap, Sectoral.
  - **Concentration**: Herfindahl-Hirschman Index (HHI) for fund weights and category weights.
  - **Fund Stock Overlap**: Pairwise Jaccard similarity and Weighted Stock Overlap percentage.
  - **Risk & Performance**: Annualized return (CAGR), Volatility ($\sigma$), Sharpe ratio, Max Drawdown based on NAV history.
  - **Investor Suitability**: Compares portfolio equity % and risk characteristics against investor age, risk profile, and investment horizon.
  - **Anomalies**: Identifies high expense ratios (> 2.0%), single fund weight (> 40%), or excess fund count (> 10).

### 3.6 Evidence System
- **Technology**: Immutable Python data classes / Pydantic models.
- **Role**: Attaches explicit evidence metadata (source, calculation method, data date, confidence score) to every calculated metric.

### 3.7 LLM Intelligence Layer
- **Technology**: Provider Abstraction (OpenAI / Gemini / Mock LLM), Pydantic structured parsing.
- **Role**: Converts verified findings into personalized, investor-friendly natural language explanations without introducing unbacked facts or performing math.

### 3.8 Insight Validation & Prioritization
- **Technology**: Pydantic, Rule engine.
- **Role**: Filters LLM insights against evidence references, drops unsupported claims, and ranks findings deterministically by priority (`HIGH`, `MEDIUM`, `LOW`).

---

## 4. Architectural Decisions & Trade-Offs

1. **Monolithic FastAPI Backend vs Microservices**:
   - *Decision*: Single monolithic FastAPI service.
   - *Rationale*: A microservices architecture for a prototype introduces unnecessary network overhead and operational complexity. High modularity is maintained via python package separation (`analytics/`, `evidence/`, `llm/`, `services/`).

2. **Deterministic Analytics vs LLM Analysis**:
   - *Decision*: All financial math is strictly deterministic in Python; LLM is restricted to explanation synthesis.
   - *Rationale*: Guarantees 100% mathematical precision, eliminates financial hallucinations, and ensures compliance with engineering guidelines.

3. **Hybrid Data Ingestion Strategy**:
   - *Decision*: Real-time NAV fetch via `MFAPI.in` combined with local Enriched Holdings DB for security-level stock weights and an offline `MockDataProvider`.
   - *Rationale*: Solves the absence of free, reliable real-time endpoints for Indian mutual fund stock holdings while preserving live NAV calculation capability.
