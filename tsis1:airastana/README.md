# Air Astana Legal Compliance AI Agent - JTBD Analysis

## Assignment Overview

**Course:** Cloud Computing for Big Data  
**Assignment:** TSIS Week 4
**Company:** Air Astana Group  
**Internal Problem:** Legal Compliance - Regulatory Review Process  
**Date:** February 11, 2026

---

## Executive Summary

This project analyzes Air Astana's organizational readiness for AI transformation and proposes an AI agent for legal compliance automation. The analysis follows three phases:

1. **Strategic Diagnosis** - Organizational audit using Cagan's Product Operating Model
2. **Deep Discovery** - Jobs-to-be-Done (JTBD) interview to identify root problems
3. **Managerial Defense** - Financial ROI calculation and governance risk assessment

**Final Recommendation:** Conditional approval with phased pilot approach due to high governance risk despite strong financial returns.

---

## Phase 1: Strategic Diagnosis (Cagan Audit)

### System Prompt Used

```markdown
ROLE: Senior Product Management Consultant trained in Marty Cagan's Product Operating Model

OBJECTIVE: Audit Air Astana's organizational structure to determine if they are 
"Product-Led" or stuck in "IT Service Mode"

ANALYSIS FRAMEWORK:
1. Mercenaries vs. Missionaries - Do teams deliver requirements or solve problems?
2. Project vs. Product Funding - Annual budgets or continuous funding?
3. IT vs. Product - Is technology a cost center or business driver?
4. Output vs. Outcome - Measure features shipped or business results?

INSTRUCTIONS:
- Read Annual Report, ESG Report, Strategy documents
- Compare against framework above
- Generate 1-page Transformation Memo with specific page citations
- Identify gaps between stated strategy and actual operations
```

### Transformation Memo Output

**TO:** Board of Directors, Air Astana  
**FROM:** External Product Transformation Auditor  
**DATE:** October 28, 2025  
**SUBJECT:** Product Operating Model Maturity Assessment

**EXECUTIVE SUMMARY**

Air Astana operates in "IT Service Mode" (Feature Factory). Technology is treated as a cost center to manage rather than a strategic business driver. This creates bottlenecks that prevent the organization from scaling digital capabilities.

**EVIDENCE OF FEATURE FACTORY BEHAVIOR**

* **Mercenary Language (Page 12):** Digital initiatives framed as projects to "deliver" and "launch" rather than problems to solve for customers. Teams execute roadmaps defined by management rather than discovering solutions.

* **Project-Based Governance (Page 55):** Strategic Planning Committee and Finance Committee control "investment projects" through annual budgeting cycles. This prevents continuous iteration and learning.

* **IT-Business Separation (Page 55, 58):** Organizational charts show clear division between "Business" and "Digital/IT" functions. IT serves business requirements rather than co-creating value as integrated teams.

**STRATEGIC DISCONNECTS**

The company claims "Excellence" and "Efficiency" as strategic pillars (Page 18), but Non-Financial KPIs (Page 19) measure only operational metrics (on-time performance, load factor). Zero digital product outcomes (app conversion rate, digital self-service adoption, customer retention via digital channels) appear in corporate scorecards. Management rewards operational maintenance, not innovation.

**PRESCRIPTION**

1. Establish cross-functional product teams assigned to business problems with autonomy to discover solutions
2. Shift from annual project budgets to continuous product funding based on outcomes
3. Replace output metrics (features shipped) with outcome metrics (customer behavior change) in corporate scorecards

---

## Phase 2: Deep Discovery (JTBD Interview)

### Problem Selection

Based on the Cagan Audit, I identified **Legal Compliance** as the critical bottleneck. Compliance officers must manually review 15-20 regulatory documents weekly (CAA Kazakhstan, EASA, IATA, Ministry of Labor) and cross-reference against 300+ internal policies.

### User Persona

**Name:** Yerlan Suleimenov  
**Role:** Senior Legal Compliance Officer, Air Astana  
**Experience:** 10 years in aviation law  
**Current State:**
- Reviews 15-20 regulatory documents per week from multiple sources
- Manually cross-references new regulations against 300+ internal policies
- Backlog of 6 weeks due to processing speed limitations
- Spends 60% of time on document comparison vs. strategic analysis

### Five Whys Interview

**Q1: What is your biggest challenge in legal compliance work?**

The volume of regulatory updates. Last week: 3 CAA airworthiness directives, IATA Dangerous Goods update, Ministry of Labor overtime rule changes. Each requires reading, analysis, and cross-referencing against our Operations Manual. Current backlog is 6 weeks.

**Q2: Why does processing regulatory updates take so much time?**

No centralized system. Each regulator uses different formats (CAA PDFs, IATA online portal, EUR-Lex). Must manually read 40-50 page documents to find 2 relevant paragraphs, then cross-reference against 300+ policies. Example: EU261 amendment took 12 hours to trace which customer service procedures needed revision.

**Q3: Why can't you delegate or systematize this work?**

Risk is too high. Cannot delegate legal interpretation to junior staff. Misinterpreting an EASA safety directive could result in Air Operator Certificate suspension. Example: European carrier fined €400,000 for missing crew rest requirement amendment. One interpretation error led to 8 weeks of non-compliance. Compliance requires legal judgment, not just process.

**Q4: Why is legal judgment so critical?**

Fear of catastrophic error. A missed CAA directive could lead to aircraft grounding, fines, or safety incidents. Must verify every regulation carefully. Example: If I misread "aircraft with 50,000+ flight hours need inspection" as "60,000+ hours," aircraft at 55,000 hours continue flying without required inspection. Potential structural failure risk.

**Q5: Why does this problem matter to Air Astana's business strategy?**

Compliance bottleneck prevents market expansion. Board wants to enter India (DGCA) and China (CAAC), but each new jurisdiction adds 10-15 monthly regulatory updates. Cannot scale current manual process. Competitors (Turkish Airlines, Emirates) have legal tech platforms that process regulations in days vs. our weeks. We missed Delhi route launch window last quarter because Legal couldn't guarantee DGCA compliance readiness in time. Turkish Airlines launched instead.

### Root Cause Analysis

| Level | Finding |
|-------|---------|
| Surface Problem | Too many regulatory updates (15-20/week) |
| Process Issue | No centralized system, manual cross-referencing |
| Delegation Barrier | Cannot delegate legal judgment, catastrophic error risk |
| Root Cause | Fear of missing critical requirement that causes license suspension or safety incident |
| Business Impact | Compliance bottleneck blocks market expansion, competitive disadvantage |

**Key Insight:** The problem is not speed or efficiency. It is risk mitigation through augmented legal judgment. The solution must increase confidence in completeness, not just reduce processing time.

### Job to be Done

**"When I receive a new aviation regulatory update, I want to quickly identify all impacts to our operations with confidence that I have not missed critical requirements, so I can ensure continuous compliance without fear of catastrophic oversight."**

---

## Phase 2: Product Requirements Document

### Product Name

ComplianceGuard AI Agent

### User Story

As a Senior Legal Compliance Officer at Air Astana, I need an AI agent that ingests regulatory documents and cross-references them against our internal policy repository, because manual review creates a 6-week backlog and poses existential risk (license suspension, safety incidents, competitive disadvantage).

### Functional Requirements

**FR1: Multi-Source Regulatory Ingestion**
- Ingest documents from CAA Kazakhstan (PDF), EASA (EUR-Lex), IATA (online portal), Ministry of Labor
- Support PDF, HTML, XML formats
- Output structured text with metadata (regulation ID, effective date, jurisdiction)

**FR2: Policy Cross-Reference Engine**
- Semantic search across 300+ Air Astana policy documents
- Identify policies impacted by new regulation clauses
- Flag conflicts between jurisdictions (Kazakhstan vs. EU rules)
- Output impact analysis report with confidence scores

**FR3: Legal Clause Extraction**
- Extract key requirements from regulatory text
- Identify changes from previous versions (diff analysis)
- Summarize: What changed? Who is affected? Required actions?
- Highlight compliance deadlines
- Output 1-page executive summary per regulation

**FR4: Risk Flagging**
- Categorize by risk level:
  - CRITICAL: Affects safety, AOC compliance, penalty >$50K
  - HIGH: Impacts operational procedures or customer policies
  - MEDIUM: Administrative changes
  - LOW: Informational updates
- Output prioritized queue for officer review

**FR5: Audit Trail**
- Source citations (regulation page numbers, clause IDs)
- Reasoning chain for each recommendation
- Human approval checkpoint before policy updates
- Immutable log for regulatory audits

### Non-Functional Requirements

**Data Residency:** All Air Astana documents must remain in Kazakhstan jurisdiction. If using cloud AI, implement VPN and encryption. No external model training on proprietary data.

**Accuracy:** AI must cite sources for all claims. Implement confidence scores for uncertain interpretations. Red flag outputs where AI cannot ground response in source documents.

**Availability:** 99.5% uptime during business hours (8 AM - 6 PM Almaty time). Generate impact analysis within 15 minutes of document upload.

**Scalability:** Support 50 regulatory documents per week. Handle policy repository growth to 500+ documents over 2 years.

### Success Metrics

| Metric | Current State | Target State | Timeframe |
|--------|---------------|--------------|-----------|
| Compliance Processing Time | 12 hours per document | 2 hours per document | 90 days |
| Backlog | 6 weeks | 1 week | 90 days |
| Missed Critical Changes | Unknown | Zero | 12 months |
| Strategic Analysis Time | 40% of total | 70% of total | 180 days |
| Time to Respond to Auditor | 3 days | 4 hours | 90 days |

### Out of Scope (MVP)

- Automatic policy rewriting (AI suggests, humans write)
- Real-time regulatory monitoring (batch processing only)
- Legal contract review (regulations only)
- Multi-language NLP beyond English/Russian

---

## Phase 3: Managerial Defense

### Financial Analysis

#### Time Savings Calculation

**Baseline:**
- Current processing time: 12 hours per regulatory document
- Documents per week: 17 (average)
- Weekly hours spent: 85 hours
- AI-assisted processing time: 2 hours per document
- Weekly hours with AI: 14 hours
- **Time saved per week: 71 hours**

**Conservative Estimate:** 10 hours saved per compliance officer per week

#### Personnel Cost Savings

**Kazakhstan Salary Data (2025):**
- Average national monthly salary: ₸448,620 KZT
- Legal professional sector premium: +40%
- Senior Legal Compliance Officer: ₸630,000 KZT/month (₸7,560,000 KZT/year)
- Hourly rate: ₸3,937 KZT/hour

**Annual Savings:**
- Time saved per officer: 10 hours/week × 52 weeks = 520 hours/year
- Officers using system: 3
- Total hours saved: 1,560 hours/year
- **Direct savings: 1,560 × ₸3,937 = ₸6,141,720 KZT/year ($13,800 USD)**

**Avoided Hiring (Strategic Benefit):**
- Market expansion to India and China requires 2 additional compliance officers
- Cost to hire: 2 × ₸7,560,000 = ₸15,120,000 KZT/year
- **Total annual benefit: ₸21,261,720 KZT ($47,800 USD)**

#### Technology Costs

**Claude API Pricing (Sonnet 4.5):**
- Input tokens: $3.00 per million tokens
- Output tokens: $15.00 per million tokens

**Usage Estimation:**
- Input per document: 33,000 tokens (regulatory doc + policy cache + system prompt)
- Output per document: 2,300 tokens (summary + analysis + risk flag)
- Weekly processing: 17 documents
- Annual input tokens: 29.2 million
- Annual output tokens: 2.0 million
- **Annual API cost: $118 USD (₸52,500 KZT)**
- **With 30% buffer: $153 USD (₸68,000 KZT)**

**Infrastructure Costs (Year 1):**

| Item | Cost (KZT) |
|------|-----------|
| Development (Internal IT) | ₸3,000,000 |
| Cloud Hosting | ₸500,000 |
| Data Security/Encryption | ₸800,000 |
| Claude API | ₸68,000 |
| Training & Change Management | ₸400,000 |
| **Total Year 1** | **₸4,768,000** |

**Recurring Annual Costs:**

| Item | Cost (KZT) |
|------|-----------|
| Cloud Hosting | ₸500,000 |
| Data Security | ₸300,000 |
| Claude API | ₸68,000 |
| Maintenance (10% dev cost) | ₸300,000 |
| **Total Recurring** | **₸1,168,000** |

#### ROI Calculation

**Scenario 1: Full Benefits (with avoided hiring)**

| Year | Benefits | Costs | Net Benefit | ROI |
|------|----------|-------|-------------|-----|
| Year 1 | ₸21,261,720 | ₸4,768,000 | ₸16,493,720 | 346% |
| Year 2 | ₸21,261,720 | ₸1,168,000 | ₸20,093,720 | 1,720% |
| Year 3 | ₸21,261,720 | ₸1,168,000 | ₸20,093,720 | 1,720% |

**Payback Period:** 2.7 months

**Scenario 2: Conservative (direct savings only)**

| Year | Benefits | Costs | Net Benefit | ROI |
|------|----------|-------|-------------|-----|
| Year 1 | ₸6,141,720 | ₸4,768,000 | ₸1,373,720 | 29% |
| Year 2 | ₸6,141,720 | ₸1,168,000 | ₸4,973,720 | 426% |
| Year 3 | ₸6,141,720 | ₸1,168,000 | ₸4,973,720 | 426% |

**Payback Period:** 9.3 months

**Financial Conclusion:** Project is economically viable under both scenarios. Conservative estimate shows positive ROI within 10 months.

### Governance and Risk Analysis

#### Kazakhstan Regulatory Environment

**AI Ethics Guidelines (2024):**
- Data sovereignty: AI systems processing corporate data must store within Kazakhstan or EAEU jurisdictions
- Algorithmic transparency: Organizations must explain AI decisions to regulators
- Human-in-the-loop: Critical decisions require human oversight

**Compliance Status:**
- Transparency: PRD mandates source citations and reasoning chains (COMPLIANT)
- Human oversight: Officers retain final approval authority (COMPLIANT)
- Data sovereignty: HIGH RISK (see below)

#### Data Residency Risk

**Issue:** Claude API processes data in US/EU data centers. Kazakhstan's Law on Personal Data Protection (2013, amended 2021) may prohibit:
- Transferring Air Astana internal policies to foreign servers
- Sending CAA regulatory documents to non-Kazakhstan cloud infrastructure
- Processing data revealing operational details of critical national infrastructure

**Specific Concerns:**
1. CAA Kazakhstan approval may be required for AI use in aviation compliance
2. Cross-border data transfer to US/EU requires regulatory approval from Ministry of Digital Development
3. Some CAA directives classified as "For Official Use Only" cannot be processed on foreign infrastructure

**Risk Assessment:**

| Risk Factor | Likelihood | Impact | Overall |
|-------------|-----------|--------|---------|
| CAA prohibits foreign AI use | Medium | Critical | HIGH |
| Data residency violation fines | Medium | High | MEDIUM-HIGH |
| Government audit reveals non-compliance | High | High | HIGH |

#### AI Hallucination Risk

**Danger:** Claude can generate plausible but incorrect information. In legal compliance context:
- CAA directive: "Inspections every 100 flight hours OR 30 days, whichever first"
- AI misinterprets: "Inspections every 100 flight hours"
- Officer updates policy based on AI output
- Result: Non-compliance during audit, potential ₸50M KZT fine and aircraft grounding

**Mitigation:**
- Mandatory source citations (no unsupported claims)
- Confidence scores for uncertain interpretations
- Red flag system when AI cannot ground response in source
- Human review checkpoint before any policy update

**Residual Risk:** Industry standard LLM error rate on specialized legal text is 2-5%. For Air Astana, where single mistake can cost millions or endanger lives, this is unacceptable without additional safeguards.

**Recommendation:** Implement Shadow Mode pilot where AI generates recommendations but officers complete work manually. Compare AI to human decisions for 3 months. Deploy for real use only if error rate below 1% and all errors are low-severity.

#### Regulatory Precedent

**Aviation Industry AI Use:**
- EASA (2023): Allows AI in non-safety-critical functions with rigorous validation and human oversight
- FAA: Requires auditability (trace every decision to source)
- IATA: Encourages AI adoption but warns against over-reliance

**Kazakhstan-Specific:**
- No explicit regulation on AI in aviation compliance as of February 2026
- No precedent of Kazakhstani airlines using AI for legal compliance
- Regulatory gap creates regulatory risk: CAA could retroactively prohibit or fine Air Astana

**Recommendation:** Legal team should draft formal inquiry to CAA Kazakhstan before deployment. Request regulatory sandbox exemption to pilot system under CAA supervision.

### Decision Matrix

| Criterion | Weight | Score (1-10) | Weighted Score |
|-----------|--------|--------------|----------------|
| Financial ROI | 25% | 9 | 2.25 |
| Technical Feasibility | 15% | 8 | 1.20 |
| Legal Risk (Data Residency) | 30% | 3 | 0.90 |
| AI Accuracy/Safety | 20% | 5 | 1.00 |
| Change Management | 10% | 7 | 0.70 |
| **TOTAL** | 100% | - | **6.05/10** |

**Interpretation:** Score above 7.0 = Strong GO, 5.0-7.0 = Conditional GO, below 5.0 = NO-GO

### Final Recommendation

**CONDITIONAL GO - Proceed with Phased Pilot Approach**

**Financial Assessment:** Strong ROI (346% Year 1) with acceptable payback period (2.7-9.3 months depending on scenario). Project creates clear economic value.

**Governance Assessment:** High regulatory risk due to data residency requirements and lack of CAA approval precedent. Cannot proceed with cloud-based deployment without addressing legal constraints.

**Recommended Approach:**

**Phase 1: Regulatory Approval and Shadow Mode (Months 1-3)**
- Legal team drafts formal inquiry to CAA Kazakhstan requesting approval for AI-assisted compliance monitoring
- Deploy AI in Shadow Mode (runs parallel to humans, results not used operationally)
- Track error rate, user satisfaction, time savings in controlled environment
- **Gate:** Proceed only if CAA provides written approval and Shadow Mode demonstrates below 1% error rate on critical issues

**Phase 2: On-Premise Deployment (Months 4-6)**
- Pivot to self-hosted open-source LLM (Llama 3 or Mistral) on Air Astana servers in Almaty
- Trade-off: Slightly lower AI accuracy but eliminates data sovereignty risk
- Cost impact: Higher infrastructure (₸2M for GPU servers) but zero API fees
- Deploy for CAA Kazakhstan regulations only (narrowest scope)
- **Gate:** Proceed only if zero critical errors in 6 months and 30% time savings achieved

**Phase 3: Full Expansion (Months 7-12)**
- Expand to EASA, IATA, Ministry of Labor regulations
- Integrate with workflow management system
- Prepare for market expansion (India, China) with AI-powered compliance capacity

**Critical Success Factors:**
1. CAA Kazakhstan provides explicit regulatory approval
2. AI accuracy validated below 1% error rate on safety-critical regulations
3. Data sovereignty solution implemented (on-premise or government waiver)
4. User adoption above 80% (officers actually use the tool)
5. Zero high-profile compliance failures during pilot period

**Alternative Scenarios:**

If CAA denies approval: Repurpose development toward internal use cases not involving external regulations (e.g., commercial contract drafting). Salvages approximately 40% of investment.

If open-source LLM accuracy too low: Negotiate with Anthropic for on-premise Claude deployment (enterprise option, $50K-$100K USD/year). Project becomes break-even in Year 1 but remains strategically valuable.

---

## Conclusion

Air Astana faces a legal compliance bottleneck that prevents market expansion. The ComplianceGuard AI Agent addresses this problem with strong financial returns (346% ROI, 2.7-month payback). However, deployment requires careful governance risk management due to Kazakhstan data residency laws and lack of regulatory precedent for AI in aviation compliance.

The phased pilot approach balances innovation opportunity against regulatory risk. Success depends on securing CAA approval and validating AI accuracy in controlled conditions before operational deployment.
