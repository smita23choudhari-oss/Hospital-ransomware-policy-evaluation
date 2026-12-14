# Policy Evaluation Memo (PUBH 6012)

| | |
|---|---|
| **To** | Xavier Becerra, Secretary, US Department of Health and Human Services (HHS) |
| **From** | Smita Sudesh Choudhari, MPH Candidate (Global Health) |
| **Date** | 09/04/2026 |
| **Re** | What policy action should HHS take to reduce ransomware-driven hospital care disruptions and associated patient harm? |

---

## Background

Ransomware attacks increasingly disrupt hospital operations in the United States, affecting clinical workflows that depend on electronic systems (electronic health records, radiology, lab interfaces, medication administration, scheduling, and communications). These events are more than data or financial incidents: they create patient safety risk by delaying care, forcing diversion, and degrading continuity of operations.

**Status quo (policy baseline).** Under current policy, hospital cybersecurity expectations are largely driven by (1) HIPAA Security Rule compliance, (2) voluntary best practices promoted through HHS and the Health Sector Coordinating Council (eg, the HHS 405(d) Health Industry Cybersecurity Practices [HICP]), and (3) uneven state, payer, and accreditation expectations.<sup>1–3</sup> HHS has recently emphasized shifting the sector toward stronger accountability through its healthcare cybersecurity strategy, but much of the system still operates without uniform minimum standards tied to participation in federal health programs.<sup>1</sup>

**Magnitude and measurable disruption.** In 2023, ransomware incidents reportedly affected 141 hospitals, with average downtime of ~21 days, implying approximately **2,961 hospital-days of disruption annually** (141 × 21).<sup>4</sup> This downtime reflects operational impairment, not just billing disruption. In parallel, peer-reviewed analyses have found that cyberattacks on hospitals are associated with measurable deterioration in patient outcomes (eg, increased mortality or worse clinical performance in affected periods), consistent with the mechanism of delayed or diverted care.<sup>5</sup>

**Why this persists (root causes; GRC/Fishbone summary).** A root-cause lens suggests ransomware harm is enabled by predictable weaknesses that map to governance, risk, and compliance (GRC) domains:

- **Governance (Management):** cybersecurity treated as an IT expense rather than enterprise patient safety risk; limited board-level accountability and unclear risk ownership.<sup>1</sup>
- **Technology (Machines):** legacy operating systems/medical devices that are difficult to patch; weak segmentation; insufficient immutable/offline backups.<sup>2,3</sup>
- **People (Manpower):** shortages of trained security staff in smaller hospitals; inconsistent phishing and role-based training for clinical users.<sup>2</sup>
- **Methods (Process):** slow patch cycles; weak business continuity planning; variable incident response maturity; vendor remote-access exposure.<sup>2,3</sup>
- **External/vendor factors:** third-party compromise and ransomware-as-a-service scale the threat beyond what individual hospitals can manage alone.<sup>1,4</sup>

```mermaid
flowchart LR
    G[Governance<br/>IT expense, not patient-safety risk] --> P
    T[Technology<br/>legacy systems, weak segmentation, no immutable backups] --> P
    M[People<br/>security staff shortages, uneven training] --> P
    R[Methods<br/>slow patching, weak continuity planning] --> P
    E[External / vendor<br/>third-party compromise, RaaS] --> P
    P((Ransomware-driven<br/>hospital downtime<br/>& patient harm))
```

## Criteria

This memo evaluates three options using two criteria, applied consistently across options.

**Criterion 1 – Federal cost**
*Measure:* Estimated 10-year federal outlays (appropriations, staffing, contracts, implementation, and oversight).

**Criterion 2 – Effectiveness**
*Measure:* Estimated percent reduction in annual ransomware-attributable "hospital-days of clinically significant downtime."
*Baseline:* 2,961 downtime-days/year (141 hospitals × 21 days).<sup>4</sup>
Clinically significant downtime refers to disruptions affecting core clinical operations (eg, EHR/lab/radiology/medication workflows) rather than minor administrative inconvenience.

## Options

### Option 1: Voluntary "Cyber-Hygiene" Incentive Grants (Targeted Subsidies)

**Policy action (what changes vs status quo).** HHS would seek congressional appropriations to create a targeted grant program (potentially administered through ASPR and/or CMS) to support hospitals — prioritizing rural and safety-net facilities — in implementing core controls aligned with HHS cybersecurity performance goals and the NIST Cybersecurity Framework (eg, MFA, asset inventory, segmentation, endpoint detection, and immutable/offline backups).<sup>1,6</sup>

**Federal cost (10-year outlays). High (~$1.2 billion/10 years).**
*Rationale:* A meaningful program must fund multi-year upgrades and technical assistance across a large pool of under-resourced facilities. Even modest average awards (eg, $300,000–$500,000) across a few thousand eligible facilities over several years can reach the low billions. (This memo uses $1.2B as a planning estimate.)

**Effectiveness (reduction in downtime-days). Moderate (~25% reduction).**
*Rationale:* Grants can reduce downtime by enabling backups, segmentation, and staff training. However, because participation is voluntary, uptake will likely be incomplete, skewing toward better-resourced organizations with grant-writing capacity. Voluntary programs also may not fully correct the governance problem (boards may not sustain investment after grant periods). Estimated reduction: ~25% (≈740 fewer downtime-days/year).

**Balanced critique.** Option 1 is equity-supportive and politically feasible, but its voluntary nature limits system-wide impact and yields variable adherence.

### Option 2: Mandatory Minimum Cybersecurity Standards via CMS Conditions of Participation (CoPs)

**Policy action (what changes vs status quo).** HHS would direct CMS to initiate rulemaking to incorporate minimum cybersecurity requirements into Medicare hospital Conditions of Participation (and/or Conditions for Coverage, as applicable). Requirements could be based on HHS performance goals and NIST CSF functions (Identify/Protect/Detect/Respond/Recover), with phased timelines and allowances for technical assistance.<sup>1,6</sup> Hospitals would be required to demonstrate compliance as a condition of participation in Medicare/Medicaid, similar in concept to other patient-safety-related CoP expectations (eg, emergency preparedness).

**Federal cost (10-year outlays). Low (~$80 million/10 years).**
*Rationale:* Primary federal costs are rulemaking, guidance, surveyor/audit capacity, and technical support infrastructure. Most compliance spending occurs at the hospital level (not counted in this federal outlay measure).

**Effectiveness (reduction in downtime-days). High (~60% reduction).**
*Rationale:* This option changes governance incentives by tying minimum cyber readiness to reimbursement eligibility, pushing cybersecurity to the board/enterprise-risk level. It can reduce likelihood (through required protective controls like MFA and patch management programs) and reduce impact (through required backup and recovery plans). Estimated reduction: ~60% (≈1,777 fewer downtime-days/year).

**Balanced critique.** Option 2 is the most effective but risks unintended consequences if requirements are implemented too rapidly for rural hospitals. Phasing, technical assistance, and limited hardship pathways are essential to avoid exacerbating access issues.

### Option 3: Regional Federal "Cyber-Response" Hubs (Shared Incident Response & Recovery)

**Policy action (what changes vs status quo).** HHS would establish and fund regional response hubs coordinated with CISA and existing HHS cyber resources to provide shared incident response, recovery assistance, and readiness support (eg, tabletop exercises, forensic triage, backup restoration advising) for hospitals lacking in-house teams.

**Federal cost (10-year outlays). Medium (~$450 million/10 years).**
*Rationale:* Requires sustained staffing (high-cost cyber personnel), tooling, travel, and 24/7 readiness across multiple regions.

**Effectiveness (reduction in downtime-days). Moderate (~40% reduction).**
*Rationale:* Response hubs primarily reduce impact/duration (faster restoration and continuity workflows), but they do not systematically reduce the probability of initial compromise across the whole sector. Estimated reduction: ~40% (≈1,184 fewer downtime-days/year).

**Balanced critique.** Option 3 improves resilience and is especially helpful for rural facilities, but it is reactive. It may also create mild "moral hazard" if some organizations defer preventive investment expecting federal response capacity.

## Recommendation

**Recommend Option 2: Mandatory Minimum Standards via CMS Conditions of Participation.**

Option 2 provides the highest expected reduction in ransomware-related clinically significant downtime at the lowest federal outlay. It directly addresses the root governance and compliance gap identified in the background: without minimum standards tied to participation in federal programs, cybersecurity remains uneven and often underprioritized. While Option 3 improves recovery, it does not sufficiently reduce the likelihood of breach; Option 1 improves capacity but cannot ensure broad, sustained adoption.

To mitigate access risks, CMS should phase implementation, prioritize high-impact controls first (eg, MFA, immutable backups, segmentation), and pair rulemaking with targeted technical assistance for rural/safety-net hospitals consistent with HHS strategy.<sup>1</sup>

## Summary Table

| Criterion (Measures) | Option 1: Voluntary Grants | Option 2: CMS CoPs Mandatory Standards | Option 3: Regional Response Hubs |
|---|---|---|---|
| 10-year federal cost (USD) | $1.2B | **$80M** | $450M |
| Effectiveness: % reduction in annual ransomware-attributable hospital-days of clinically significant downtime | 25% | **60%** | 40% |

## References

1. US Department of Health and Human Services. *Healthcare Sector Cybersecurity: Introduction to the Strategy of the U.S. Department of Health and Human Services.* Published December 2023. Accessed April 9, 2026. https://www.hhs.gov/about/news/2023/12/xx/healthcare-cybersecurity-strategy.html
2. Health Sector Coordinating Council Cybersecurity Working Group; US Department of Health and Human Services, 405(d) Program. *Health Industry Cybersecurity Practices (HICP): Managing Threats and Protecting Patients.* Accessed April 9, 2026. https://405d.hhs.gov/
3. US Department of Health and Human Services. *HIPAA Security Rule.* Accessed April 9, 2026. https://www.hhs.gov/hipaa/for-professionals/security/index.html
4. McGlave, C. C., et al. (2023). "Ransomware Attack Associated With Disruptions in Hospital Operations and Patient Outcomes." *JAMA Network Open.* https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2804585
5. Emsisoft. *The State of Ransomware in the US: Report and Statistics 2023.* Published 2024. Accessed April 9, 2026. https://www.emsisoft.com/en/blog/
6. National Institute of Standards and Technology. *Cybersecurity Framework (CSF) 2.0.* Published 2024. Accessed April 9, 2026. https://www.nist.gov/cyberframework
