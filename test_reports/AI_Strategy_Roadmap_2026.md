# Artificial Intelligence Strategy & Roadmap
## Corporate Initiative Document — 2026–2028
**Author:** Office of the CTO  
**Classification:** Internal — Leadership Distribution  
**Last Updated:** March 28, 2026

---

## 1. Executive Overview

This document outlines the company's strategic approach to artificial intelligence adoption across product, operations, and customer experience for the three-year period 2026–2028. Following a comprehensive assessment conducted in Q4 2025, the AI Steering Committee has aligned on four strategic pillars: **Augmented Products**, **Intelligent Operations**, **Data Foundation**, and **Responsible AI Governance**.

AI is no longer a differentiator — it is rapidly becoming a baseline expectation from enterprise customers. This strategy reflects the urgency of accelerating AI integration while ensuring we build on a trusted, compliant, and scalable foundation.

---

## 2. Strategic Pillars

### 2.1 Augmented Products

Our core software products will be enhanced with embedded AI capabilities across the product lifecycle. Priority initiatives include:

- **SmartAssist Copilot** — An in-app AI assistant that surfaces relevant insights, automates routine tasks, and provides contextual guidance to end users. Target launch: Q3 2026.
- **Predictive Analytics Module** — Machine learning models embedded into the reporting suite to forecast trends, flag anomalies, and recommend actions. Will leverage customer data with opt-in consent. Target launch: Q4 2026.
- **Natural Language Query (NLQ)** — Allowing users to query their data using plain English rather than SQL or custom query builders. Prototype complete; full release targeted Q2 2026.
- **Automated Document Processing** — AI extraction and classification of uploaded documents (invoices, contracts, compliance filings), reducing manual data entry. Pilot with 10 enterprise customers beginning May 2026.

Estimated investment: $18.4 million over 36 months. Expected incremental ARR impact: $22–28 million by end of 2028.

### 2.2 Intelligent Operations

AI will be applied internally to improve operational efficiency, reduce cost, and accelerate decision-making:

- **Customer Support Automation** — AI-powered tier-1 support handling common queries, reducing support ticket volume directed to human agents by an estimated 35–45%. Vendor selected (internal platform). Rollout: Q2–Q3 2026.
- **Sales Intelligence** — AI-assisted lead scoring, churn prediction, and opportunity prioritisation surfaced directly in Salesforce. Pilot with EMEA sales team: April 2026.
- **HR & Talent Analytics** — Predictive models for employee retention risk, high-potential identification, and workforce planning. Compliance review underway with Legal and People teams.
- **Code Generation Tooling** — Deployment of AI coding assistants (Claude Code + internal tooling) across the engineering organisation. 60% of engineers already using pilot tooling as of Q1 2026; full rollout Q2 2026.

Estimated annual operational savings by 2027: $9.1 million.

### 2.3 Data Foundation

AI capabilities are only as strong as the underlying data infrastructure. Key investments include:

- **Unified Data Platform** — Consolidating 14 fragmented data stores into a single governed data lakehouse (Snowflake + dbt). Programme underway; Phase 1 completion Q3 2026.
- **Real-time Data Pipelines** — Event streaming infrastructure (Kafka) to enable real-time model inference and personalisation. Architecture finalised; implementation begins Q2 2026.
- **Data Quality & Lineage** — Automated data quality monitoring, schema validation, and full lineage tracking. Partner: Monte Carlo Data. Contract signed March 2026.
- **Feature Store** — Centralised repository of reusable ML features to accelerate model development and ensure consistency across teams. MVP delivery: Q4 2026.

### 2.4 Responsible AI Governance

Embedding ethics, transparency, and compliance into every AI initiative:

- **AI Ethics Framework** — Published internally March 2026. Covers fairness, transparency, explainability, and human oversight requirements. All AI projects must complete an Ethics Impact Assessment before production deployment.
- **Model Risk Management** — Formal review process for high-risk AI models (those affecting hiring, credit, or customer outcomes). Aligned with emerging EU AI Act requirements.
- **Privacy-by-Design** — All AI features involving customer data require Privacy Impact Assessments and explicit data processing agreements. No customer data will be used for third-party model training without explicit consent.
- **AI Incident Response Plan** — Defined process for identifying, escalating, and remediating AI model failures or bias events. Tabletop exercise scheduled Q2 2026.

---

## 3. Organisational Enablement

### 3.1 AI Centre of Excellence (CoE)

A central AI CoE was established in January 2026 with 12 full-time staff including data scientists, ML engineers, and an AI Ethics Officer. The CoE serves as:
- Internal consultancy and review body for AI projects
- Custodian of shared infrastructure, tooling, and standards
- Training and upskilling resource for the broader organisation

### 3.2 Skills & Training

An AI Literacy Programme launched in February 2026 for all staff (not just technical roles). Mandatory for all employees by June 30, 2026. Advanced tracks available for product managers, analysts, and engineers.

Target: 85% of employees complete foundational AI literacy by Q3 2026.

### 3.3 Partnerships and Vendors

| Partner | Capability | Status |
|---------|-----------|--------|
| Anthropic | LLM API (Claude) — Product AI features | Active |
| Snowflake | Data lakehouse | Active |
| Monte Carlo | Data quality & observability | Contracted |
| Databricks | ML platform & MLflow | Evaluation |
| AWS Bedrock | Model hosting & inference | Evaluation |

---

## 4. Investment Summary

| Year | Total AI Investment | % of Revenue |
|------|-------------------|--------------|
| 2026 | $24.2 million | 4.2% |
| 2027 | $19.8 million | 3.1% |
| 2028 | $16.4 million | 2.3% |

The decline in absolute investment from 2027 reflects the maturation of foundational infrastructure, with a shift toward ongoing operational costs and incremental product development.

---

## 5. Success Metrics

| Metric | 2026 Target | 2028 Target |
|--------|------------|------------|
| AI-assisted product features live | 3 | 8 |
| % of support tickets auto-resolved | 20% | 45% |
| Data platform consolidation | Phase 1 complete | Fully unified |
| Employee AI literacy completion | 85% | 100% |
| Incremental ARR from AI features | $4M | $25M |
| Operational savings from AI | $3M | $12M |

---

## 6. Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| Model hallucination in customer-facing features | Medium | High | Human-in-the-loop review; confidence thresholds; user feedback loops |
| Regulatory changes (EU AI Act, GDPR) | High | Medium | Proactive compliance programme; legal monitoring |
| Data quality issues undermining model accuracy | High | High | Monte Carlo monitoring; data quality SLAs |
| Internal resistance to AI adoption | Medium | Medium | Change management programme; leadership communication |
| Vendor lock-in | Low | Medium | Multi-vendor evaluation; open standards where possible |

---

## 7. Conclusion

This three-year AI strategy positions the company to lead in AI-augmented enterprise software while building the governance structures needed to do so responsibly. The pace of AI advancement demands urgency, but not at the expense of trust. Executing well on these four pillars — Augmented Products, Intelligent Operations, Data Foundation, and Responsible AI Governance — will create durable competitive advantage and measurable value for customers, employees, and shareholders alike.

The AI Steering Committee will review progress against this roadmap quarterly, with a full strategy refresh scheduled for Q4 2026.
