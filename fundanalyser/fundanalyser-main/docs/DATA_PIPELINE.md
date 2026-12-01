# Data Pipeline & Ingestion Architecture

## 1. Overview
The Data Ingestion Layer is responsible for looking up mutual fund schemes, retrieving daily Net Asset Value (NAV) histories, loading underlying security holdings, and normalizing all raw responses into validated Pydantic data models (`Fund`, `FundHolding`, `Evidence`).

---

## 2. Provider Abstraction Architecture

```
                    ┌────────────────────────────┐
                    │ DataProviderInterface (ABC)│
                    └─────────────┬──────────────┘
                                  │
         ┌────────────────────────┼────────────────────────┐
         ▼                        ▼                        ▼
┌──────────────────┐    ┌───────────────────┐    ┌───────────────────┐
│  MFAPIProvider   │    │ EnrichedProvider  │    │ MockDataProvider  │
│ (Live AMFI NAVs) │    │(Stock Holdings DB)│    │(Offline Fallback) │
└──────────────────┘    └───────────────────┘    └───────────────────┘
```

---

## 3. Provider Implementations

### 3.1 `MFAPIProvider` (Primary Live Data Source)
- **Endpoint**: `https://api.mfapi.in/mf/{scheme_id}`
- **Responsibility**: Queries AMFI daily NAV history, scheme metadata, AMC name, and current NAV.
- **Caching & Timeouts**: Async HTTP request with 4-second timeout limit. In-memory dictionary cache to prevent redundant external API calls during batch operations.

### 3.2 `EnrichedHoldingProvider` (Security-Level Holdings)
- **Data Store**: Local normalized database containing top security stock holdings and weights for mainstream Indian equity and hybrid schemes.
- **Responsibility**: Provides underlying stock breakdowns (e.g. HDFC Bank, Reliance, Infosys, ICICI Bank) needed for stock overlap and concentration calculations.

### 3.3 `MockDataProvider` (Deterministic Fallback)
- **Responsibility**: Guarantees zero downtime if external APIs fail or when running in disconnected environments.
- **Data Coverage**: Contains complete synthetic NAV histories, scheme characteristics, and stock holdings for 15+ representative mutual fund schemes.

---

## 4. Provenance Metadata Recording
Every data item ingested records:
- `source`: Provider name (`MFAPI`, `SEBI_DISCLOSURE`, `MOCK_PROVIDER`).
- `source_reference`: Endpoint URL or file reference.
- `retrieved_at`: ISO timestamp of ingestion.
- `data_date`: As-of date for the NAV or portfolio disclosure.
- `reliability`: Rating score from 0.0 to 1.0 based on source authority.

---

## 5. Error Classification & Graceful Degradation

| Failure Mode | System Detection | Recovery Action | User Impact |
| :--- | :--- | :--- | :--- |
| **API Timeout (> 4s)** | `httpx.TimeoutException` | Fallback to local cached data or MockDataProvider. | Analysis completes seamlessly using cached NAVs. |
| **Invalid Scheme ID** | HTTP 404 / `status: FAIL` | Search scheme name in enriched database or attempt fuzzy matching. | Warning added to response: `"Scheme X unverified"`. |
| **Missing Stock Holdings**| Security list empty | Skip security-level overlap for that specific scheme. | Overlap calculation reports `"Insufficient security-level data"`. |
| **Conflicting NAV Dates** | NAV date disparity > 30 days| Flag stale NAV data in evidence limitations. | User notified of stale data in evidence drawer. |
