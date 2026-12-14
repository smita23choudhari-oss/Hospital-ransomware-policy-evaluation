# Reducing Ransomware-Driven Hospital Care Disruptions
### A policy evaluation for the US Department of Health and Human Services

**Author:** Smita Sudesh Choudhari, MPH Candidate (Global Health)
**Course:** PUBH 6012 – Policy Evaluation Memo

Ransomware attacks don't just steal data — they take EHRs, labs, radiology and medication systems offline, delaying and diverting patient care. This project evaluates three federal policy options for reducing ransomware-driven hospital downtime, and backs the memo's recommendation with a small, reproducible cost-effectiveness analysis.

📄 **[Read the full policy memo](memo/policy_memo.md)** · 🌐 **[Interactive summary](https://smita23choudhari-oss.github.io/Hospital-ransomware-policy-evaluation/)** (see *GitHub Pages* below)

---

## The problem in one number

> **141 hospitals × ~21 days of downtime ≈ 2,961 hospital-days of clinically significant disruption per year** (2023).

Root causes span governance (cyber treated as an IT cost, not a patient-safety risk), technology (legacy systems, weak segmentation, no immutable backups), people (security staff shortages), process (slow patching, weak continuity planning) and external factors (vendor compromise, ransomware-as-a-service).

## Options evaluated

| | Option | Mechanism | 10-yr federal cost | Reduction in downtime-days | Downtime-days averted / yr | Federal cost per day averted* |
|---|---|---|---|---|---|---|
| 1 | Voluntary cyber-hygiene incentive grants | Prevention (voluntary) | $1.2B | 25% | 740 | $162,107 |
| **2** | **Mandatory minimum standards via CMS Conditions of Participation** | **Prevention + recovery (mandatory)** | **$80M** | **60%** | **1,777** | **$4,503** |
| 3 | Regional federal cyber-response hubs | Recovery (reactive) | $450M | 40% | 1,184 | $37,994 |

\*10-year federal cost ÷ (downtime-days averted per year × 10). Hospital-side compliance costs are outside the federal-outlay criterion.

![Cost vs effectiveness](figures/cost_vs_effectiveness.png)

## Recommendation

**Option 2 — mandatory minimum cybersecurity standards through Medicare/Medicaid Conditions of Participation.**

- **Most effective and cheapest:** it *dominates* both alternatives (lower federal cost **and** higher effectiveness).
- **Addresses the root cause:** tying cyber readiness to reimbursement moves it to the board/enterprise-risk level.
- **Robust:** in a one-way sensitivity analysis varying every cost and effectiveness estimate by ±50%, Option 2 stays the most cost-effective in every scenario. Options 1 and 3 could not match it even at 100% effectiveness.
- **Equity safeguards:** phased timelines, high-impact controls first (MFA, immutable backups, segmentation), technical assistance and hardship pathways for rural/safety-net hospitals.

| Downtime-days averted | Cost per day averted |
|---|---|
| ![](figures/downtime_days_averted.png) | ![](figures/cost_per_day_averted.png) |

## Repository structure

```
├── memo/
│   ├── policy_memo.md            # Full memo in Markdown
│   └── Policy_Evaluation_Memo.pdf  # Original submitted PDF
├── data/
│   ├── policy_options.csv        # Cost & effectiveness estimates per option
│   └── baseline.csv              # Baseline downtime parameters and sources
├── analysis/
│   └── evaluate_options.py       # Cost-effectiveness, dominance, sensitivity, break-even
├── results/                      # Generated CSV outputs
├── figures/                      # Generated charts
├── docs/
│   └── index.html                # Interactive summary (GitHub Pages)
├── requirements.txt
└── LICENSE
```

## Reproduce the analysis

```bashgit clone https://github.com/smita23choudhari-oss/Hospital-ransomware-policy-evaluation.git
cd hospital-ransomware-policy-evaluation
pip install -r requirements.txt
python analysis/evaluate_options.py
```

This regenerates everything in `results/` and `figures/`. To test your own assumptions, edit `data/policy_options.csv` and rerun.

## GitHub Pages

The `docs/` folder contains a self-contained interactive page with sliders for each option's cost and effectiveness. To publish it: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `/docs`**.

## Methods & limitations

- Cost and effectiveness values are **planning estimates** from the memo, not empirical program evaluations; the sensitivity analysis exists to show how much the conclusion depends on them (it doesn't, much).
- The cost criterion counts **federal outlays only**. Option 2 shifts most compliance cost to hospitals, which matters for rural/safety-net financial strain.
- The baseline uses a single year (2023) of reported incidents; under-reporting is likely.
- Effects are treated as independent; options could be combined (e.g., CoP standards + targeted grants for rural hospitals).

## Key references

- HHS, *Healthcare Sector Cybersecurity Strategy* (Dec 2023)
- HSCC & HHS 405(d), *Health Industry Cybersecurity Practices (HICP)*
- HHS, *HIPAA Security Rule*
- McGlave et al., JAMA Network Open (2023) — ransomware and patient outcomes
- Emsisoft, *The State of Ransomware in the US 2023*
- NIST, *Cybersecurity Framework 2.0* (2024)

Full citations are in the [memo](memo/policy_memo.md#references).

## License

Text and figures: CC BY 4.0. Code: MIT. See [LICENSE](LICENSE).
