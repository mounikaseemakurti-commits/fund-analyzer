# Evidence & Provenance System Documentation

## 1. Goal & Philosophy
The Evidence System guarantees that **every claim, finding, or recommendation emitted by the LLM Intelligence Layer is backed by immutable, verifiable evidence**.

If an observation cannot be linked to verified evidence (data date, source, metric value, transformation method), it is **strictly rejected** before reaching the final API response.

---

## 2. Evidence Architecture

```
                                  ┌───────────────────────────┐
                                  │ Deterministic Engine      │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │ Evidence Generation Engine│
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │ Immutable Evidence Store  │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
┌──────────────────────────┐      ┌───────────────────────────┐
│ LLM Intelligence Layer   ├─────►│ Insight Claim Validator   │
└──────────────────────────┘      └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │ Final Verified Insights   │
                                  └───────────────────────────┘
```

---

## 3. Evidence Object Schema

```json
{
  "evidence_id": "ev_alloc_01",
  "source": "DETERMINISTIC_ANALYTICS",
  "source_reference": "app.analytics.allocation.calculate_allocations",
  "retrieved_at": "2026-08-14T18:40:00Z",
  "data_date": "2026-08-10",
  "field": "asset_allocation.EQUITY",
  "value": 85.4,
  "transformation": "Sum of holding values categorized as EQUITY / Total portfolio value",
  "confidence": 1.0
}
```

---

## 4. Evidence Validation Rules
1. **Mandatory Evidence Requirement**: Every `Insight` object must contain at least 1 valid `Evidence` reference (`len(insight.evidence) >= 1`).
2. **Confidence Threshold**: Evidence confidence must be $\ge 0.70$.
3. **Data Freshness Disclosure**: If `data_date` is older than 60 days, the Evidence System automatically appends a disclosure in `insight.limitations`.
4. **Conflicting Data Guard**: If two sources report conflicting NAVs or asset categories, the system tags the lower-confidence source and adds a warning to the final output.
