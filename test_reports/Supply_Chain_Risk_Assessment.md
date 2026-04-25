# Global Supply Chain Risk Assessment
### Operations & Procurement Division
**Report Date:** April 3, 2026  
**Risk Review Cycle:** Quarterly  
**Classification:** Confidential — Internal Use Only

---

## Executive Summary

This report assesses current and emerging supply chain risks affecting the organisation's hardware procurement, third-party software dependencies, and logistics operations. The overall supply chain risk rating for Q2 2026 is assessed as **MEDIUM-HIGH**, unchanged from Q1 2026 but elevated relative to the pre-2024 baseline. Key drivers include ongoing semiconductor supply constraints, geopolitical tensions affecting Asia-Pacific shipping lanes, and concentration risk in the organisation's top-tier supplier base.

Three risks have been upgraded in severity this quarter: rare earth material availability (upgraded from LOW to MEDIUM), AI chip procurement lead times (upgraded from MEDIUM to HIGH), and port congestion at key logistics nodes (upgraded from LOW to MEDIUM).

---

## 1. Semiconductor & Hardware Procurement

### 1.1 AI/GPU Chip Supply (Risk Level: HIGH)

The market for high-performance AI accelerators (NVIDIA H100/H200, AMD MI300) remains severely constrained. Lead times for enterprise GPU orders have extended to 14–22 months for new customers without existing allocation agreements. Our data centre expansion programme, which requires 480 additional GPU units by Q3 2026, is at risk.

**Current status:** 310 units secured under existing allocation. 170 units outstanding, with confirmed delivery dates for only 82 of these. The remaining 88 units are on allocation waitlists with two vendors.

**Mitigation actions taken:**
- Engaged AWS and Azure for capacity as interim cloud compute while hardware arrives
- Opened parallel procurement channel with AMD (MI300X) as alternative
- Escalated to executive sponsor for vendor relationship leverage

**Residual risk:** HIGH. Even with cloud interim capacity, the data centre expansion critical path is delayed by an estimated 6–8 weeks.

### 1.2 General Server & Networking Hardware (Risk Level: MEDIUM)

Lead times for standard server hardware have normalised to 8–12 weeks, down from 20+ weeks in 2023–2024. Networking equipment (switches, load balancers) remains at 14–18 weeks for enterprise-grade configurations.

No current shortages are expected to affect planned infrastructure projects, provided procurement orders are placed by June 2026.

### 1.3 Rare Earth Materials (Risk Level: MEDIUM — Upgraded)

Export restrictions on gallium and germanium introduced by China in mid-2025 continue to affect downstream semiconductor manufacturing. While our organisation does not source materials directly, the impact on tier-2 and tier-3 suppliers is being monitored. Two of our hardware suppliers have flagged potential component cost increases of 8–15% for H2 2026 delivery.

---

## 2. Software & Cloud Dependencies

### 2.1 Critical Third-Party Software Vendors (Risk Level: MEDIUM)

The organisation relies on 47 third-party software platforms rated as "critical" (meaning a failure or outage would directly disrupt revenue-generating operations). Of these:

- 12 are single-vendor with no evaluated alternative
- 6 have had one or more significant outages in the past 12 months
- 3 are currently undergoing acquisition processes that introduce uncertainty

**Vendors of concern:**
- **DataSync Pro** (real-time ETL platform) — Acquired by a private equity firm in February 2026. Terms of service review underway; contract renewal due September 2026.
- **SecureVault** (credential management) — Experienced two outages totalling 9 hours in Q1 2026. SLA remediation credits claimed; vendor engineering review completed. Performance has stabilised.
- **LegacyBridge** (ERP integration middleware) — No active development since 2024; vendor appears to be in wind-down. Migration to alternative (MuleSoft) is in planning, targeting Q4 2026 completion.

### 2.2 AI/LLM API Providers (Risk Level: LOW)

The organisation uses third-party LLM APIs (Anthropic Claude, OpenAI) for product features. Both providers maintain enterprise SLAs with 99.9% uptime commitments. A multi-provider architecture is in design to reduce dependency on any single LLM vendor. Risk is currently LOW but is subject to review as regulatory scrutiny of AI providers increases.

### 2.3 Cloud Infrastructure (Risk Level: LOW)

Primary cloud provider (AWS) maintains robust SLAs. Multi-region deployment is in place for production workloads. A secondary cloud provider (GCP) is used for specific AI workloads. No single-region concentration risk exists for tier-1 services.

---

## 3. Logistics & Physical Distribution

### 3.1 Shipping Lane Disruptions (Risk Level: MEDIUM)

Ongoing security incidents in the Red Sea have rerouted significant container shipping volume around the Cape of Good Hope, adding 10–14 days to Asia-Europe shipping times and increasing freight costs by an estimated 22% versus H1 2025 rates. Hardware shipments from APAC manufacturing partners are affected.

**Impact on organisation:** Three hardware shipments in Q1 2026 were delayed by 8–17 days. No production outages resulted, but buffer stock was consumed earlier than planned.

**Mitigation:** Increased safety stock targets for critical hardware components from 30 days to 60 days cover. Air freight used selectively for high-priority, time-critical components.

### 3.2 Port Congestion (Risk Level: MEDIUM — Upgraded)

Port congestion at the Port of Los Angeles and Port of Rotterdam has worsened in Q1 2026, with average container dwell times increasing to 6.2 days and 4.8 days respectively (up from 4.1 and 3.2 days in Q4 2025). This is attributed to a combination of labour disputes, increased post-Chinese New Year volume, and inspection backlogs.

### 3.3 Customs & Trade Compliance (Risk Level: MEDIUM)

New US tariff classifications for certain technology hardware categories came into effect January 1, 2026. The Trade Compliance team has completed a full Harmonised Tariff Schedule reclassification review. Three product categories have been reclassified, resulting in a cumulative $340k additional duty cost for Q1 2026 shipments. Ongoing monitoring is in place.

---

## 4. Supplier Concentration Risk

The organisation's top 5 suppliers account for 61% of total procurement spend:

| Supplier | % of Spend | Category | Single-Source? |
|---------|-----------|----------|---------------|
| Dell Technologies | 22% | Hardware | No |
| Microsoft | 14% | Software/Cloud | Partial |
| NVIDIA | 11% | AI Hardware | Yes* |
| Cisco | 8% | Networking | No |
| Snowflake | 6% | Data Platform | No |

*NVIDIA is sole-source for GPU hardware meeting current performance requirements. AMD qualification is underway.

Supplier concentration is a Board-level monitored risk. The Procurement team is tasked with reducing the top-5 concentration ratio to below 55% by end of 2026.

---

## 5. Emerging Risks on Watch List

| Risk | Current Level | Trend | Next Review |
|------|-------------|-------|------------|
| Taiwan Strait geopolitical tension | MEDIUM | Worsening | Q3 2026 |
| EU supply chain due diligence regulation (CSDDD) | LOW | Emerging | Q3 2026 |
| Cybersecurity attack on key supplier | MEDIUM | Stable | Q2 2026 |
| Domestic workforce shortages in logistics | LOW | Stable | Q4 2026 |
| Carbon border adjustment mechanism (EU CBAM) | LOW | Emerging | Q3 2026 |

---

## 6. Recommended Actions

1. **Immediate** — Escalate GPU procurement to Board level; secure interim cloud compute commitments for Q3 data centre expansion timeline.
2. **Q2 2026** — Complete AMD GPU qualification process to reduce NVIDIA single-source dependency.
3. **Q2 2026** — Finalise DataSync Pro contract renewal strategy ahead of September deadline; evaluate MuleSoft as parallel option.
4. **Q3 2026** — Increase safety stock levels for networking hardware ahead of planned H2 infrastructure projects.
5. **Q4 2026** — Complete LegacyBridge migration to MuleSoft; retire dependency on unsupported middleware.
6. **Ongoing** — Monthly supplier health reviews for the 12 critical single-source software vendors.

---

## Conclusion

The supply chain environment in Q2 2026 remains challenging, with AI hardware procurement representing the most acute near-term risk. The organisation's proactive mitigation posture — including cloud interim capacity, parallel vendor qualification, and increased safety stock targets — provides meaningful protection against the most likely disruption scenarios. However, the combination of geopolitical uncertainty, logistics volatility, and critical vendor concentration means the overall risk level is unlikely to return to pre-2024 norms in the near term. Continued vigilance and quarterly risk reviews are essential.
