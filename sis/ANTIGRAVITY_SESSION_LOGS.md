# Antigravity Session Logs
## LexAI — AI Contract Risk Analyzer
**Course:** Cloud Computing & Big Data — SIS Week 12  
**Student:** Aituov  
**Date:** April 2026  
**Tool Used:** Claude (claude.ai) as AI Coding Agent  

---

## Overview

These logs document the full architect-directed AI development session for LexAI — an AI-powered contract risk analyzer built for SMEs and small law firms in Kazakhstan. The student acted strictly as Product Architect: defining the problem, designing the system, and directing the AI agent through every implementation decision. No core application logic was written manually.

---

## Session 1 — Problem Definition & Technology Selection

**Architect Prompt:**
> Define a real SME/B2B problem in Kazakhstan that an AI agent can solve. Propose a project for the Week 12 lab.

**Architectural Decision:**
Selected the legal/contracts domain. Problem identified: SMEs in Almaty sign supplier agreements, leases, and service contracts without legal review due to cost. A lawyer review costs $150–400 per contract. Businesses routinely accept auto-renewal traps, unlimited liability clauses, and foreign jurisdiction disputes without knowing.

**Proposed Solution:**
AI Contract Clause Analyzer — upload a PDF contract, receive a structured risk assessment with plain-English explanations and negotiation recommendations.

**Technology Stack Selected:**
- **Interface:** Streamlit (browser-based, no installation for end users)
- **AI Model:** Initially Anthropic Claude API → rejected (requires paid API key)
- **Revised AI Model:** Google Gemini (free tier, no credit card required)
- **PDF Parsing:** pdfplumber
- **Language:** Python

**Rationale for Gemini:**
Google AI Studio provides a free API key at aistudio.google.com with no billing account required. 500 requests/day, 10 requests/minute, $0 cost. Ideal for a student project and SME deployment.

---

## Session 2 — Initial Build & Critical Bug: Deprecated Model

**Architect Prompt:**
> Build the Streamlit app using Google Gemini API. Separate AI logic from UI logic.

**Agent Output:**
First version built using `gemini-2.0-flash` model.

**Architect Intervention — Model Deprecation Caught:**
Research confirmed that `gemini-2.0-flash` was deprecated on **March 3, 2026** and retired. The agent's training data was outdated. Any code referencing this model would throw a 404 error at runtime.

**Correction Directed:**
> Switch model to `gemini-2.5-flash` — the current stable free-tier model as of April 2026.

**Verified Current Free Tier Models (April 2026):**
- `gemini-2.5-flash` ✅ Stable, free
- `gemini-2.5-flash-lite` ✅ Stable, free  
- `gemini-2.5-pro` ✅ Stable, free (lower rate limits)
- `gemini-2.0-flash` ❌ Deprecated March 2026

**Lesson:** AI coding agents cannot self-correct for post-training API changes. The architect must verify external dependencies independently.

---

## Session 3 — Architecture Decision: Module Separation

**Architect Prompt:**
> Split the application into two decoupled modules. AI logic must be independent of UI logic.

**Architectural Decision:**

```
lexai/
├── analyzer.py     ← All AI logic. Zero Streamlit imports.
├── app.py          ← All UI logic. Imports from analyzer.py only.
├── generate_sample.py
├── requirements.txt
└── README.md
```

**Rationale:**
- `analyzer.py` can be tested independently without running the UI
- `app.py` can be replaced (e.g., swap Streamlit for FastAPI) without touching AI logic
- Clean separation of concerns follows production software architecture standards

**`analyzer.py` responsibilities:**
- `extract_text()` — PDF parsing via pdfplumber
- `build_model()` — Gemini client initialization
- `analyze()` — System prompt + API call + JSON parsing
- `to_html_report()` — Standalone HTML report generation

**`app.py` responsibilities:**
- Session state management
- File upload and text input handling
- Result rendering
- Error surface and user messaging

---

## Session 4 — System Prompt Engineering

**Architect Prompt:**
> Design a system prompt that forces Gemini to act as a contract lawyer and return structured JSON output. Define the exact schema.

**Final System Prompt Design:**

```
You are a senior contract lawyer specializing in risk analysis 
for SMEs in Kazakhstan and Central Asia.

Return ONLY a valid JSON object with this structure:
{
  "contract_type": "...",
  "overall_risk": "High|Medium|Low",
  "overall_summary": "...",
  "clauses": [
    {
      "clause_title": "...",
      "risk_level": "High|Medium|Low",
      "original_text": "verbatim excerpt, max 200 chars",
      "plain_explanation": "...",
      "recommendation": "..."
    }
  ]
}
```

**Key Design Decisions:**

| Decision | Rationale |
|---|---|
| `response_mime_type="application/json"` | Forces Gemini to return machine-parseable JSON, eliminates markdown wrapping |
| `temperature=0.1` | Near-deterministic output. Legal analysis requires precision, not creativity |
| `original_text` field required | Every clause must cite verbatim text from the document — makes hallucinations immediately detectable |
| 5–10 clause count bounds | Prevents both superficial analysis (too few) and noise (too many) |
| `contract_type` field | Forces the model to identify what kind of document it is before analyzing |
| Explicit edge case instruction | If document is not a contract, return empty clauses and explain in summary |

**Focus Areas Defined in Prompt:**
Liability & indemnification, termination asymmetry, auto-renewal traps, payment penalties, IP ownership, non-compete/non-solicitation, dispute resolution jurisdiction, data sharing, force majeure.

---

## Session 5 — Billing & API Key Investigation

**Architect Prompt:**
> Student found their Google account is on a Paid billing tier with Visa card linked. Is this safe? How to ensure zero cost?

**Investigation Result:**
Student's account showed `Postpay` billing with Visa ••••5642 linked. However:
- All transactions showed $0.00 for Feb, Mar, Apr 2026
- The student also had a separate AI Studio project `SISCI` on **Free tier** (confirmed in screenshot)

**Architectural Decision:**
Use the `SISCI` project API key — it shows "Free tier" in the Billing Tier column at aistudio.google.com. No billing account linked = physically impossible to incur charges.

**Token Efficiency Analysis Conducted:**

| Component | Tokens |
|---|---|
| System prompt | ~400 tokens |
| Contract text (truncated at 30,000 chars) | ~7,500 tokens |
| JSON output | ~800–1,500 tokens |
| **Total per analysis** | **~9,000–10,000 tokens** |

At 500 free requests/day: well within limits for any realistic use case.

---

## Session 6 — Critical Bug: Browser Crash

**Problem Reported:**
> App keeps crashing the browser.

**Architect Diagnosis:**
Root cause identified: the clause rendering loop was injecting raw HTML strings via `st.markdown(unsafe_allow_html=True)` inside a Python for-loop. On every Streamlit rerun (triggered by any button click or input change), all HTML blocks were re-rendered simultaneously. With 8–10 complex HTML clause cards, this caused progressive browser memory degradation and eventual crash.

**Additional contributing factors:**
- 200+ lines of CSS injected via `st.markdown()` on every rerun
- No `@st.cache_resource` on the Gemini model builder
- All clause cards were raw `<div>` blocks with inline styles

**Fix Directed:**

1. **Replace HTML loop with native components:**
   ```python
   # ❌ Before — crashes browser
   for clause in clauses:
       st.markdown(f"<div class='card'>...{clause}...</div>", unsafe_allow_html=True)
   
   # ✅ After — native Streamlit, no crash
   for clause in clauses:
       with st.expander(f"{emoji} {title}"):
           st.code(clause["original_text"])
           st.write(clause["plain_explanation"])
           st.success(clause["recommendation"])
   ```

2. **Reduce CSS to ~50 lines** — only transforming what native components cannot do
3. **Use CSS transforms on native Streamlit components** instead of replacing them with raw HTML
4. **One-time HTML injection** for logo/header only — not inside any loop

**Result:** Browser crash eliminated. All features preserved.

---

## Session 7 — Final UI Polish

**Architect Prompt:**
> Frontend design is poor. Rebuild with premium aesthetics without reintroducing the crash bug.

**Design Direction Given:**
Dark navy law-firm aesthetic. Gold accent color `#c9a84c`. Typography: Cormorant Garamond (serif display) + DM Sans (body). Minimal, confident, professional.

**CSS Strategy:**
Rather than injecting custom HTML components (which caused crashes), CSS selectors target Streamlit's own rendered DOM elements:

```css
/* Transform native metrics into premium cards */
[data-testid="stMetric"] { 
    background: #0d1420; 
    border: 1px solid #12191f; 
    border-radius: 10px; 
}

/* Transform native expanders into clause cards */
[data-testid="stExpander"] {
    background: #0d1420 !important;
    border: 1px solid #12191f !important;
    border-radius: 10px !important;
}
```

**Key UI Features Delivered:**
- Risk score banner with dynamic color per overall risk level
- Contract type badge auto-detected by AI
- 4-column metric row (Total Flagged, High, Medium, Low)
- Clause cards sorted High → Medium → Low, High-risk expanded by default
- Colored 3px indicator strip per clause (red/yellow/green)
- HTML report download (standalone, shareable)
- JSON download (machine-readable)

---

## Session 8 — IT4IT Documentation

**Architect Prompt:**
> Generate a full IT4IT Product Lifecycle Report as a Word document for submission.

**Document Generated:** `IT4IT_LexAI_Report.docx`

**Structure:**
1. Cover page with project metadata
2. Executive Summary
3. The Problem (S2P) — Kazakhstan SME context, cost analysis
4. Architecture & Agent-Directed Development (R2D)
5. IT4IT Value Stream Mapping Table (all 4 streams)
6. Delivery & Consumption (R2F)
7. Monitoring & Correction (D2C) — FinOps, hallucination mitigation, error handling
8. Reflective Summary — bottlenecks, lessons, implications
9. Grading Self-Assessment Table

---

## Session 9 — Sample Contract PDF

**Architect Prompt:**
> Generate a realistic dummy contract PDF with multiple risky clauses for testing.

**Generated:** `sample_contract.pdf`

**Risky Clauses Deliberately Included:**

| Clause | Risk | Type |
|---|---|---|
| 5% monthly compounding late fee | High | Payment Penalty |
| 120-day auto-renewal notice window | High | Auto-Renewal Trap |
| All IP owned by Provider permanently | High | IP Ownership |
| $100 total liability cap | High | Liability Cap |
| Client indemnifies Provider for Provider's negligence | High | Indemnification |
| 5-year non-solicitation, $50,000 penalty | High | Non-Compete |
| Customer data shared with third-party partners | Medium | Data Privacy |
| Arbitration in Singapore, no Kazakhstani courts | Medium | Jurisdiction |
| Provider can terminate anytime, Client needs 24 months | Medium | Termination Asymmetry |
| Governed by British Virgin Islands law | Low | Governing Law |
| Provider can use Client name in marketing | Low | Confidentiality |
| Service changes without notice | Low | Service Modification |

---

## Final Deliverables Summary

| File | Purpose |
|---|---|
| `app.py` | Streamlit web application (312 lines) |
| `analyzer.py` | AI logic module — Gemini API, PDF parsing, report generation |
| `IT4IT_LexAI_Report.docx` | Full IT4IT & Reflective Summary document |
| `sample_contract.pdf` | Test contract with 12 deliberate risk clauses |
| `generate_sample.py` | Script to regenerate the sample PDF |
| `requirements.txt` | Python dependencies |
| `README.md` | Setup and usage instructions |

---

## Key Architectural Decisions Summary

| Decision | Made By | Rationale |
|---|---|---|
| Gemini over Anthropic/OpenAI | Architect | Free tier, no credit card |
| gemini-2.5-flash over 2.0-flash | Architect | 2.0 deprecated March 2026 |
| analyzer.py / app.py separation | Architect | Testability, replaceability |
| response_mime_type=application/json | Architect | Enforces structured output |
| temperature=0.1 | Architect | Precision over creativity |
| 30,000 char truncation | Architect | Token efficiency, covers all real contracts |
| Native Streamlit over raw HTML | Architect | Prevents browser crash |
| CSS transforms on native components | Architect | Premium UI without instability |
| original_text field in schema | Architect | Hallucination detection |
| Free tier AI Studio project | Architect | Zero billing risk |

---

*These logs represent the complete record of architect-directed AI agent development for LexAI. All implementation was performed by the AI coding agent (Claude) under the architectural direction of the student.*
