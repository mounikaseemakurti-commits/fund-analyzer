# LLM Intelligence Layer Architecture & Design

## 1. Role & Strict Constraints
The LLM Intelligence Layer is designed with a strict boundary:
- **What the LLM DOES**:
  - Interprets pre-verified deterministic analytics and evidence.
  - Contextualizes findings against the investor's age, goal, and horizon.
  - Synthesizes findings into natural, non-jargon, investor-friendly language.
  - Explains **why** observed facts matter to the investor.
  - Suggests cautious, non-directive next steps supported by evidence.
- **What the LLM NEVER DOES**:
  - Performs calculations, returns estimation, or calculates allocations.
  - Invents fund names, stock holdings, NAV values, or expense ratios.
  - Guarantees future investment returns or stock performance.
  - Fills missing data gaps with guesses.

---

## 2. LLM Provider Abstraction

```
                   ┌───────────────────────────┐
                   │   LLMInterface (ABC)      │
                   └─────────────┬─────────────┘
                                 │
        ┌────────────────────────┼────────────────────────┐
        ▼                        ▼                        ▼
┌───────────────┐        ┌───────────────┐        ┌───────────────┐
│ OpenAIProvider│        │ GeminiProvider│        │ MockLLMProvider│
│  (gpt-4o-mini)│        │(gemini-flash) │        │ (Rule Engine) │
└───────────────┘        └───────────────┘        └───────────────┘
```

If no external LLM API key (`OPENAI_API_KEY` or `GEMINI_API_KEY`) is set in `.env`, the system defaults seamlessly to the `MockLLMProvider`, which uses deterministic template synthesis over verified evidence.

---

## 3. Strict Structured Output Enforcement
The LLM prompt requires a strict JSON array matching the Pydantic `Insight` schema:

```json
{
  "insight_id": "ins_overlap_01",
  "priority": "HIGH",
  "category": "OVERLAP",
  "title": "High Stock Overlap Between Parag Parikh Flexi Cap and SBI Bluechip",
  "finding": "Both funds hold a combined 17.8% weighted overlap in HDFC Bank and Reliance Industries.",
  "why_it_matters": "Holding duplicate stock positions across multiple schemes reduces true diversification benefits and increases single-stock concentration risk.",
  "evidence": [ /* Evidence Object */ ],
  "confidence": 0.95,
  "limitations": ["Security holdings reflect the latest SEBI monthly AMC disclosure."],
  "suggested_action": "Review holding weight overlap and consider consolidating overlapping large-cap equity schemes."
}
```

---

## 4. Prompt Engineering & Grounding Constraints
Prompts pass only structured data:
- `investor_profile` JSON
- `verified_analytics` JSON
- `evidence_set` JSON

Prompt instructions explicitly state:
> *"DO NOT perform any calculations. Use ONLY the metrics provided in `verified_analytics`. Every claim in `finding` MUST be strictly derived from an evidence object in `evidence_set`. If evidence is insufficient for a category, DO NOT output an insight for that category."*

---

## 5. Retry & Fallback Mechanism
1. **Initial LLM Call**: Request structured JSON.
2. **Schema & Evidence Validation**: Attempt Pydantic parsing and evidence validation via `EvidenceValidator`.
3. **If Validation Fails**: Retry once with error feedback appended to prompt.
4. **If Retry Fails**: Fall back gracefully to `MockLLMProvider` deterministic output. System never crashes or returns malformed output.
