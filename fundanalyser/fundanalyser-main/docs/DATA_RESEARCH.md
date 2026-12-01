# Data Research: Indian Mutual Fund Data Sources

## 1. Overview
Building a reliable portfolio intelligence system for Indian mutual funds requires accurate, real-time scheme data, daily Net Asset Value (NAV) histories, asset category classifications, and underlying stock portfolio holdings. This document evaluates publicly available Indian mutual fund data sources for production usability, reliability, terms, limitations, and fallback handling.

---

## 2. Evaluation of Data Sources

### Primary Source A: MFAPI.in (AMFI Mirror API)
- **Description**: Open-source, free REST API mirroring AMFI (Association of Mutual Funds in India) official NAV data.
- **Endpoint Structure**:
  - Scheme Search / List: `https://api.mfapi.in/mf`
  - Scheme Details & NAV History: `https://api.mfapi.in/mf/{scheme_code}`
- **Data Provided**: Scheme Code (AMFI Code), Scheme Name, Fund House (AMC), Scheme Category, NAV Date, Daily NAV History.
- **Reliability & Quality**: High. Directly mirrors official AMFI published data updated daily around 11:00 PM IST.
- **Availability & Latency**: Excellent (> 99.5% uptime, ~150ms response time).
- **Limitations**: Does not contain underlying stock-level portfolio holdings or stock weights.
- **Missing Data Handling**: If a scheme code is invalid or missing historical NAV, response contains `status: FAIL`. The system catches this and flags insufficient evidence.

### Primary Source B: AMFI India Official NAV Feed
- **Description**: Official text feed hosted by the Association of Mutual Funds in India.
- **Endpoint**: `https://www.amfiindia.com/spages/NAVAll.txt`
- **Data Provided**: Scheme Code, ISIN (Growth/Reinvestment), Scheme Name, Net Asset Value, Repurchase Price, Sale Price, Date.
- **Reliability & Quality**: Official gold standard source for Indian mutual funds.
- **Limitations**: Flat pipe-delimited text file (~3-5 MB), updated once daily. High parsing overhead for single scheme lookup.
- **Usage Strategy**: MFAPI.in is used for REST querying; AMFI text endpoint serves as a backup parse target.

### Primary Source C: Enriched Mutual Fund Stock Holding Database
- **Description**: Local normalized JSON database curated from monthly AMC disclosures filed under SEBI regulations.
- **Data Provided**: Scheme ID, Fund Name, Category, AMC, Expense Ratio, Benchmark, Top Underlying Security Holdings with stock weights (e.g. HDFC Bank 8.5%, Reliance Industries 7.2%, ICICI Bank 6.8%, etc.).
- **Reliability & Quality**: High verification quality for portfolio stock-level overlap and concentration analytics.
- **Update Frequency**: Updated monthly in line with AMC SEBI reporting cycles.
- **Limitations**: Covers top 50+ mainstream Indian equity and hybrid mutual funds.
- **Missing Data Handling**: If an unlisted scheme is provided, security overlap calculations return `"Insufficient security-level data for scheme X"` while fund-level allocation calculations proceed normally.

---

## 3. Data Source Evaluation Matrix

| Source | Reliability | Update Frequency | API Available | Key Data Fields | Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MFAPI.in** | High (AMFI sync) | Daily (11 PM IST) | Yes (REST JSON) | Scheme Code, Scheme Name, AMC, Daily NAV History | No stock holdings |
| **AMFI NAV Text** | Official Gold Standard | Daily | Raw File | Scheme Code, ISIN, NAV, Date | Large text file, no holdings |
| **Enriched Holdings DB** | Verified SEBI Filings | Monthly | Local JSON Provider | Stock Holdings, Weights, Expense Ratio, Benchmark | Covers top 50+ schemes |
| **Mock Provider** | Offline Fallback | Static | Synthetic API | Complete Scheme + Stock Holdings | Used for offline dev & test isolation |

---

## 4. Fallback Architecture & Resilience
1. **Primary Route**: The pipeline attempts to resolve scheme metadata and daily NAV history via `MFAPI.in` REST API.
2. **Stock Holding Lookup**: The pipeline resolves underlying security holdings from the Enriched Holding Provider.
3. **Network Failure / Offline Mode**: If external APIs time out (> 3000ms) or fail, the `MockDataProvider` transparently supplies cached/synthetic scheme data so the application never crashes.
4. **Missing Field Strategy**: Missing optional fields (e.g. expense ratio or benchmark) are marked `None`. Analytics engines check field presence before computing dependent metrics, returning explicit `"Insufficient evidence"` markers when data is unavailable.
