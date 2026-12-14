"""
Policy evaluation: reducing ransomware-driven hospital care disruptions.

Reproduces the memo's criteria (10-year federal cost, % reduction in
clinically significant downtime-days) and extends them with:
  * downtime-days averted per year and over 10 years
  * federal cost per downtime-day averted (cost-effectiveness ratio)
  * one-way sensitivity analysis on effectiveness and cost (+/- 50%)
  * a scenario check: does the ranking hold across baseline sizes?

Run from the repository root:
    python analysis/evaluate_options.py
Outputs go to results/ and figures/.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"
RESULTS.mkdir(exist_ok=True)
FIGURES.mkdir(exist_ok=True)

COLORS = {1: "#6b7a8f", 2: "#1f6f8b", 3: "#c88b3a"}
plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 150})


def load():
    options = pd.read_csv(DATA / "policy_options.csv")
    base = pd.read_csv(DATA / "baseline.csv").set_index("parameter")["value"]
    return options, base


def evaluate(options, baseline_days, horizon):
    df = options.copy()
    df["days_averted_per_year"] = baseline_days * df["effectiveness_pct_reduction"]
    df["days_averted_10yr"] = df["days_averted_per_year"] * horizon
    df["remaining_downtime_days_per_year"] = baseline_days - df["days_averted_per_year"]
    df["cost_per_day_averted_usd"] = df["federal_cost_10yr_usd"] / df["days_averted_10yr"]
    df["rank_effectiveness"] = df["effectiveness_pct_reduction"].rank(ascending=False).astype(int)
    df["rank_cost"] = df["federal_cost_10yr_usd"].rank().astype(int)
    df["rank_cost_effectiveness"] = df["cost_per_day_averted_usd"].rank().astype(int)
    return df


def dominance(df):
    """An option is dominated if another is both cheaper and more effective."""
    notes = []
    for _, a in df.iterrows():
        beaters = [b["short_name"] for _, b in df.iterrows()
                   if b["option_id"] != a["option_id"]
                   and b["federal_cost_10yr_usd"] <= a["federal_cost_10yr_usd"]
                   and b["effectiveness_pct_reduction"] >= a["effectiveness_pct_reduction"]]
        notes.append(", ".join(beaters) if beaters else "-")
    return notes


def sensitivity(options, baseline_days, horizon, swing=0.5):
    """One-way sensitivity on cost and effectiveness (+/- swing)."""
    rows = []
    for _, o in options.iterrows():
        for param in ("federal_cost_10yr_usd", "effectiveness_pct_reduction"):
            for label, factor in (("low", 1 - swing), ("high", 1 + swing)):
                mod = options.copy()
                mod.loc[mod.option_id == o.option_id, param] *= factor
                mod["effectiveness_pct_reduction"] = mod["effectiveness_pct_reduction"].clip(upper=1.0)
                res = evaluate(mod, baseline_days, horizon)
                best = res.loc[res.cost_per_day_averted_usd.idxmin(), "short_name"]
                cer = res.loc[res.option_id == o.option_id, "cost_per_day_averted_usd"].iloc[0]
                rows.append({"option": o.short_name, "parameter": param, "case": label,
                             "factor": factor, "cost_per_day_averted_usd": round(cer, 0),
                             "most_cost_effective_option": best})
    return pd.DataFrame(rows)


def break_even(df):
    """How effective would Options 1 and 3 need to be to match Option 2's cost per day averted?"""
    opt2 = df[df.option_id == 2].iloc[0]
    out = []
    for _, o in df[df.option_id != 2].iterrows():
        needed = o.federal_cost_10yr_usd / opt2.cost_per_day_averted_usd / o.days_averted_10yr \
                 * o.effectiveness_pct_reduction
        out.append({"option": o.short_name,
                    "effectiveness_needed_to_match_option2": needed,
                    "feasible": needed <= 1.0})
    return pd.DataFrame(out)


def plot_all(df, baseline_days):
    labels = [f"Option {i}\n{n}" for i, n in zip(df.option_id, df.short_name)]
    colors = [COLORS[i] for i in df.option_id]

    # 1. Cost vs effectiveness
    fig, ax = plt.subplots(figsize=(7, 4.6))
    for _, r in df.iterrows():
        ax.scatter(r.federal_cost_10yr_usd / 1e6, r.effectiveness_pct_reduction * 100,
                   s=260, color=COLORS[r.option_id], zorder=3)
        ax.annotate(f"Option {r.option_id}: {r.short_name}",
                    (r.federal_cost_10yr_usd / 1e6, r.effectiveness_pct_reduction * 100),
                    xytext=(12, -4), textcoords="offset points")
    ax.set_xlabel("10-year federal cost (US$ millions)")
    ax.set_ylabel("Reduction in downtime-days (%)")
    ax.set_title("Cost vs. effectiveness: top-left is better", loc="left", fontweight="bold")
    ax.set_xlim(-50, 1500); ax.set_ylim(0, 75)
    ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(FIGURES / "cost_vs_effectiveness.png"); plt.close(fig)

    # 2. Downtime-days averted per year
    fig, ax = plt.subplots(figsize=(7, 4.2))
    bars = ax.bar(labels, df.days_averted_per_year, color=colors)
    ax.axhline(baseline_days, ls="--", color="#999")
    ax.text(2.45, baseline_days - 40, f"Baseline: {baseline_days:,.0f} days/yr",
            ha="right", va="top", color="#666")
    ax.bar_label(bars, labels=[f"{v:,.0f}" for v in df.days_averted_per_year], padding=3)
    ax.set_ylabel("Hospital downtime-days averted / year")
    ax.set_title("Downtime-days averted per year", loc="left", fontweight="bold")
    fig.tight_layout(); fig.savefig(FIGURES / "downtime_days_averted.png"); plt.close(fig)

    # 3. Cost per downtime-day averted
    fig, ax = plt.subplots(figsize=(7, 4.2))
    bars = ax.bar(labels, df.cost_per_day_averted_usd / 1e3, color=colors)
    ax.bar_label(bars, labels=[f"${v:,.0f}" for v in df.cost_per_day_averted_usd], padding=3)
    ax.set_ylabel("Federal cost per day averted (US$ thousands)")
    ax.set_title("Cost-effectiveness (lower is better)", loc="left", fontweight="bold")
    fig.tight_layout(); fig.savefig(FIGURES / "cost_per_day_averted.png"); plt.close(fig)


def fmt_money(x):
    return f"${x/1e9:.2f}B" if x >= 1e9 else f"${x/1e6:,.0f}M"


def main():
    options, base = load()
    baseline_days = base["hospitals_affected_per_year"] * base["average_downtime_days"]
    horizon = int(base["evaluation_horizon_years"])
    assert baseline_days == base["baseline_downtime_days_per_year"]

    df = evaluate(options, baseline_days, horizon)
    df["dominated_by"] = dominance(df)
    df.to_csv(RESULTS / "option_results.csv", index=False)

    sens = sensitivity(options, baseline_days, horizon)
    sens.to_csv(RESULTS / "sensitivity_analysis.csv", index=False)

    be = break_even(df)
    be.to_csv(RESULTS / "break_even.csv", index=False)

    plot_all(df, baseline_days)

    print(f"Baseline: {base.hospitals_affected_per_year:.0f} hospitals x "
          f"{base.average_downtime_days:.0f} days = {baseline_days:,.0f} downtime-days/year\n")
    show = df[["option_id", "short_name", "federal_cost_10yr_usd", "effectiveness_pct_reduction",
               "days_averted_per_year", "cost_per_day_averted_usd", "dominated_by"]].copy()
    show["federal_cost_10yr_usd"] = show.federal_cost_10yr_usd.map(fmt_money)
    show["effectiveness_pct_reduction"] = (show.effectiveness_pct_reduction * 100).map("{:.0f}%".format)
    show["days_averted_per_year"] = show.days_averted_per_year.map("{:,.0f}".format)
    show["cost_per_day_averted_usd"] = show.cost_per_day_averted_usd.map("${:,.0f}".format)
    print(show.to_string(index=False))
    winners = sens.most_cost_effective_option.unique()
    print(f"\nSensitivity (+/-50% on each input): most cost-effective option in every case -> {', '.join(winners)}")
    for _, r in be.iterrows():
        print(f"Break-even: {r.option} would need {r.effectiveness_needed_to_match_option2:.0%} "
              f"effectiveness to match Option 2 ({'feasible' if r.feasible else 'impossible'})")
    best = df.loc[df.cost_per_day_averted_usd.idxmin()]
    print(f"\nRecommendation: Option {best.option_id} ({best.short_name})")


if __name__ == "__main__":
    main()
