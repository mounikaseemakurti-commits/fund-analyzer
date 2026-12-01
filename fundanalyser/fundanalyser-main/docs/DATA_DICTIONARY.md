# Data Dictionary & Schema Definitions

## 1. Overview
This document specifies all data models, field definitions, types, constraints, source mappings, and missing-data behaviors across the Mutual Fund Portfolio Intelligence System.

---

## 2. InvestorProfile Model

| Field Name | Type | Constraint | Required | Source | Description & Validation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `investor_id` | `str` | Non-empty UUID/String | Yes | User Input | Unique identifier for investor profile. |
| `age` | `int` | `18 <= age <= 100` | Yes | User Input | Investor age in years. Used for age-based equity suitability. |
| `risk_profile` | `enum` | `CONSERVATIVE`, `MODERATE`, `AGGRESSIVE` | Yes | User Input | Self-declared risk tolerance. |
| `investment_goal` | `enum` | `WEALTH_CREATION`, `RETIREMENT`, `CAPITAL_PRESERVATION`, `TAX_SAVING`, `SHORT_TERM_SAFETY` | Yes | User Input | Primary financial goal. |
| `investment_horizon_years` | `int` | `1 <= horizon <= 50` | Yes | User Input | Target investment duration in years. |
| `monthly_income` | `Optional[float]`| `>= 0.0` | No | User Input | Optional monthly income in INR. |
| `liquidity_needs` | `Optional[str]`| `LOW`, `MEDIUM`, `HIGH` | No | User Input | Liquidity preference. |

---

## 3. Portfolio & PortfolioHolding Models

### Portfolio
| Field Name | Type | Constraint | Required | Source | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `portfolio_id` | `str` | Non-empty | Yes | User Input | Portfolio identifier. |
| `investor_profile` | `InvestorProfile` | Valid Model | Yes | User Input | Associated investor profile. |
| `holdings` | `List[PortfolioHolding]` | `len >= 1` | Yes | User Input | List of fund holdings in portfolio. |
| `created_at` | `datetime` | ISO Format | Yes | System | Creation timestamp. |

### PortfolioHolding
| Field Name | Type | Constraint | Required | Source | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `scheme_id` | `str` | AMFI Code / ID | Yes | User Input | AMFI Scheme Code or identifier. |
| `scheme_name` | `str` | Non-empty | Yes | User Input | Formal scheme name. |
| `invested_amount` | `float` | `> 0.0` | Yes | User Input | Amount invested in INR. |
| `units` | `Optional[float]` | `> 0.0` | No | User Input | Number of scheme units held. |
| `current_value` | `Optional[float]` | `>= 0.0` | No | User Input | Market value in INR. Defaults to invested_amount if missing. |
| `purchase_date` | `Optional[date]` | Past/Present | No | User Input | Date of initial investment. |

---

## 4. Fund & FundHolding Models

### Fund
| Field Name | Type | Constraint | Required | Source | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `scheme_id` | `str` | Unique Code | Yes | MFAPI / Enriched DB | AMFI Scheme Code. |
| `scheme_name` | `str` | Non-empty | Yes | MFAPI / Enriched DB | Full scheme name. |
| `amc_name` | `str` | Non-empty | Yes | MFAPI / Enriched DB | Asset Management Company name. |
| `category` | `enum` | `EQUITY`, `DEBT`, `HYBRID`, `COMMODITY`, `OTHER` | Yes | Enriched DB | High-level asset class. |
| `subcategory` | `str` | e.g. `Flexi Cap`, `Small Cap` | Yes | Enriched DB | SEBI scheme subcategory. |
| `nav` | `float` | `> 0.0` | Yes | MFAPI.in | Latest Net Asset Value (INR). |
| `nav_date` | `date` | YYYY-MM-DD | Yes | MFAPI.in | Date of latest NAV. |
| `benchmark` | `Optional[str]` | Non-empty | No | Enriched DB | Benchmark index (e.g., Nifty 50 TRI). |
| `expense_ratio` | `Optional[float]` | `0.0 <= x <= 5.0` | No | Enriched DB | Annual Expense Ratio percentage. |
| `aum_crores` | `Optional[float]` | `>= 0.0` | No | Enriched DB | Asset Under Management in INR Crores. |

### FundHolding (Underlying Stock Security)
| Field Name | Type | Constraint | Required | Source | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `fund_id` | `str` | Non-empty | Yes | Enriched DB | Target scheme ID. |
| `security_name` | `str` | Non-empty | Yes | Enriched DB | Company/Stock Name (e.g. HDFC Bank Ltd). |
| `weight_percentage` | `float` | `0.0 < x <= 100.0` | Yes | Enriched DB | Portfolio weight % of stock in scheme. |
| `sector` | `Optional[str]` | Non-empty | No | Enriched DB | Industry sector (e.g. Financial Services). |

---

## 5. Evidence Model

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `evidence_id` | `str` | Unique UUID for evidence record. |
| `source` | `str` | Source identifier (`MFAPI`, `AMFI`, `SEBI_DISCLOSURE`, `CALCULATED`). |
| `source_reference` | `str` | Endpoint URL or formula identifier. |
| `retrieved_at` | `datetime` | System retrieval timestamp. |
| `data_date` | `Optional[date]` | Date of underlying data point. |
| `field` | `str` | Name of metric or field verified. |
| `value` | `Any` | Numeric value or string observation. |
| `transformation` | `Optional[str]`| Formula or transformation applied. |
| `confidence` | `float` | Confidence score between 0.0 and 1.0. |

---

## 6. Insight Model

| Field Name | Type | Constraint / Allowed Values | Description |
| :--- | :--- | :--- | :--- |
| `insight_id` | `str` | Non-empty | Unique insight identifier. |
| `priority` | `enum` | `HIGH`, `MEDIUM`, `LOW` | Prioritization rank. |
| `category` | `enum` | `ALLOCATION`, `CONCENTRATION`, `OVERLAP`, `RISK_PERFORMANCE`, `SUITABILITY`, `ANOMALY` | Functional domain of insight. |
| `title` | `str` | Max 100 chars | Concise summary headline. |
| `finding` | `str` | Non-empty | Fact-based summary of findings. |
| `why_it_matters` | `str` | Non-empty | Practical impact on investor goals. |
| `evidence` | `List[Evidence]` | `len >= 1` | Supporting evidence records. |
| `confidence` | `float` | `0.0 <= x <= 1.0` | Assessment confidence. |
| `limitations` | `List[str]` | List of constraints | Nuance or missing data disclosures. |
| `suggested_action` | `str` | Non-empty | Cautious, objective recommendation. |
