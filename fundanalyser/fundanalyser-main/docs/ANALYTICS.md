# Deterministic Financial Analytics Documentation

## 1. Core Engineering Principle
All calculations, allocations, concentration indexes, matrix stock overlap percentages, volatility metrics, and suitability flags are computed **strictly deterministically using Python (Pandas/NumPy)**. The LLM is **NEVER** invoked for financial math.

If data is missing or incomplete, the system returns `"Insufficient data to calculate metric"` rather than estimating or guessing.

---

## 2. Analytics Engines & Mathematical Definitions

### 2.1 Portfolio Allocation Engine (`allocation.py`)
- **Total Portfolio Value**:
  $$V_{total} = \sum_{i=1}^{N} v_i$$
  where $v_i$ is the current market value (or invested amount if market value is unspecified) of holding $i$.

- **Fund Weight Percentage**:
  $$w_i = \frac{v_i}{V_{total}} \times 100$$

- **Asset & Category Weight Percentage**:
  $$W_c = \sum_{i \in c} w_i$$
  where $c \in \{\text{EQUITY}, \text{DEBT}, \text{HYBRID}, \text{COMMODITY}, \text{LIQUID}\}$.

---

### 2.2 Concentration Analysis Engine (`concentration.py`)
- **Herfindahl-Hirschman Index (HHI)**:
  $$HHI = \sum_{i=1}^{N} \left( \frac{v_i}{V_{total}} \times 100 \right)^2$$
- **HHI Interpretation Matrix**:
  - $HHI < 1500$: **WELL_DIVERSIFIED**
  - $1500 \le HHI \le 2500$: **MODERATE_CONCENTRATION**
  - $HHI > 2500$: **HIGH_CONCENTRATION**
- **Top Fund & Category Dominance**: Flags if any single fund $w_i > 35\%$ or single category $W_c > 65\%$.

---

### 2.3 Fund Stock Overlap Matrix Engine (`overlap.py`)
- **Jaccard Overlap Percentage**:
  $$J(A, B) = \frac{|S_A \cap S_B|}{|S_A \cup S_B|} \times 100$$
  where $S_A, S_B$ are sets of underlying stocks in Fund A and Fund B.

- **Weighted Stock Overlap Percentage**:
  $$O_{weighted}(A, B) = \sum_{s \in S_A \cap S_B} \min(w_{s, A}, w_{s, B})$$
  where $w_{s, A}$ is the weight of stock $s$ inside Fund A.

- **Threshold**: Pairs with weighted overlap $> 30\%$ are flagged as **HIGH_OVERLAP**, indicating true portfolio redundancy.

---

### 2.4 Performance & Risk Engine (`performance.py`)
- **Compound Annual Growth Rate (CAGR)**:
  $$\text{CAGR} = \left( \frac{NAV_{latest}}{NAV_{start}} \right)^{\frac{365}{D}} - 1$$
  where $D$ is the number of calendar days between $NAV_{start}$ and $NAV_{latest}$.

- **Annualized Volatility ($\sigma_{ann}$)**:
  $$\sigma_{ann} = \sigma_{daily} \times \sqrt{252}$$
  where $\sigma_{daily}$ is the standard deviation of daily logarithmic returns $r_t = \ln(NAV_t / NAV_{t-1})$.

- **Sharpe Ratio**:
  $$\text{Sharpe} = \frac{\text{CAGR} - R_f}{\sigma_{ann}}$$
  where Risk-Free Rate $R_f = 6.5\%$ (Indian Sovereign Repo Rate baseline).

- **Maximum Drawdown**:
  $$\text{Max Drawdown} = \max_{t} \left( \frac{Peak_t - NAV_t}{Peak_t} \right)$$

---

### 2.5 Investor Suitability Engine (`suitability.py`)
Configured rules comparing Portfolio Equity Weight ($E_{pct}$) against Investor Risk Profile and Horizon:

| Risk Profile | Recommended Equity Range | Max Small-Cap Exposure | Minimum Horizon |
| :--- | :--- | :--- | :--- |
| **CONSERVATIVE** | 10% – 35% | 5% | 1–3 Years |
| **MODERATE** | 40% – 70% | 15% | 3–5 Years |
| **AGGRESSIVE** | 70% – 95% | 35% | 5+ Years |

- **Suitability Mismatch Rule**: If an AGGRESSIVE investor holds $> 60\%$ conservative debt, or a CONSERVATIVE investor holds $> 60\%$ aggressive small-cap equity, a `SUITABILITY` mismatch flag is emitted.

---

### 2.6 Portfolio Anomaly Detector (`anomalies.py`)
- **Excess Fund Count**: Flags portfolios with $> 10$ funds as fragmented/over-diversified.
- **High Expense Drag**: Flags schemes with Expense Ratio $> 1.8\%$.
- **Single-Fund Dominance**: Flags any fund with portfolio weight $> 40\%$.
