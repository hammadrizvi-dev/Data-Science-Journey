"""Generate editorial PNG highlight visuals for Data-Science-Journey from live datasets."""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
ASSETS_DIR = ROOT / "assets"

PINE = "#115E59"
TERRACOTTA = "#C2410C"
CHARCOAL = "#1C1917"
STONE = "#78716C"
CREAM = "#FAF8F5"

plt.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": CREAM,
    "axes.edgecolor": "#D6D3D1",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "font.size": 10,
})


def build_superstore_and_telco_highlights() -> None:
    orders = pd.read_csv(DATA_DIR / "superstore_sales.csv")
    orders["Discount Bucket"] = pd.cut(
        orders["Discount"],
        bins=[-0.01, 0.0, 0.20, 0.40, 1.0],
        labels=["0% (Full)", "1–20%", "21–40%", ">40%"],
    )
    disc_impact = (
        orders.groupby("Discount Bucket", observed=True, as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
        .assign(Margin_Pct=lambda d: (d["Profit"] / d["Sales"]) * 100)
    )

    telco = pd.read_csv(DATA_DIR / "telco_customer_churn.csv")
    telco["Churn_Flag"] = (telco["Churn"] == "Yes").astype(int)
    contract_churn = (
        telco.groupby("Contract", as_index=False)["Churn_Flag"]
        .mean()
        .assign(Churn_Pct=lambda d: d["Churn_Flag"] * 100)
        .sort_values("Churn_Pct", ascending=False)
    )

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.1), constrained_layout=True)

    b1 = axes[0].bar(
        disc_impact["Discount Bucket"].astype(str),
        disc_impact["Margin_Pct"],
        color=[PINE if m >= 0 else TERRACOTTA for m in disc_impact["Margin_Pct"]],
        width=0.5,
    )
    axes[0].axhline(0, color=CHARCOAL, lw=1.0)
    axes[0].bar_label(b1, fmt="%+.1f%%", padding=3, fontsize=9, fontweight="bold")
    axes[0].set_ylim(disc_impact["Margin_Pct"].min() - 10, disc_impact["Margin_Pct"].max() + 8)
    axes[0].set_ylabel("Realized Profit Margin (%)")
    axes[0].set_title("Superstore (9,994 rows): >20% Discounts Erode Margin")
    axes[0].grid(axis="y", ls="--", alpha=0.35)

    b2 = axes[1].bar(
        contract_churn["Contract"],
        contract_churn["Churn_Pct"],
        color=[TERRACOTTA, STONE, PINE],
        width=0.5,
    )
    axes[1].bar_label(b2, fmt="%.1f%%", padding=3, fontsize=9, fontweight="bold")
    axes[1].set_ylim(0, 52)
    axes[1].set_ylabel("Customer Churn Rate (%)")
    axes[1].set_title("Telco Churn (7,043 rows): Month-to-Month Risk")
    axes[1].grid(axis="y", ls="--", alpha=0.35)

    fig.suptitle("Business EDA Highlights: Superstore Margin Cliff & Telco Churn", fontsize=12.5, fontweight="bold", color=CHARCOAL)
    fig.savefig(ASSETS_DIR / "eda_case_study_highlights.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def build_titanic_and_student_highlights() -> None:
    titanic = pd.read_csv(DATA_DIR / "titanic_train.csv")
    piv = (titanic.groupby(["Pclass", "Sex"])["Survived"].mean() * 100).unstack()

    students = pd.read_csv(DATA_DIR / "student_performance.csv")
    r_study = students["study_hours"].corr(students["final_marks"])

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.1), constrained_layout=True)

    x = np.arange(len(piv.index))
    w = 0.34
    b_f = axes[0].bar(x - w / 2, piv["female"], width=w, color=PINE, label="Female")
    b_m = axes[0].bar(x + w / 2, piv["male"], width=w, color=TERRACOTTA, label="Male")
    axes[0].bar_label(b_f, fmt="%.1f%%", padding=3, fontsize=8.5, fontweight="bold")
    axes[0].bar_label(b_m, fmt="%.1f%%", padding=3, fontsize=8.5, fontweight="bold")
    axes[0].set_xticks(x, [f"Class {c}" for c in piv.index])
    axes[0].set_ylim(0, 112)
    axes[0].set_ylabel("Survival Rate (%)")
    axes[0].set_title("Titanic (891 rows): Survival by Class & Sex")
    axes[0].legend(frameon=False)
    axes[0].grid(axis="y", ls="--", alpha=0.35)

    axes[1].scatter(students["study_hours"], students["final_marks"], color=PINE, alpha=0.8, edgecolor="#FFFFFF", s=45)
    m, c = np.polyfit(students["study_hours"], students["final_marks"], 1)
    xs = np.linspace(students["study_hours"].min(), students["study_hours"].max(), 50)
    axes[1].plot(xs, m * xs + c, color=TERRACOTTA, lw=2.0, label=f"OLS Fit (r = {r_study:.2f})")
    axes[1].set_xlabel("Weekly Study Hours")
    axes[1].set_ylabel("Final Marks")
    axes[1].set_title("Student Performance (100 rows): Study Hours vs. Marks")
    axes[1].legend(frameon=False)
    axes[1].grid(True, ls="--", alpha=0.35)

    fig.suptitle("Applied EDA Summary: Titanic Survival & Student Performance", fontsize=12.5, fontweight="bold", color=CHARCOAL)
    fig.savefig(ASSETS_DIR / "titanic_and_student_summary.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    build_superstore_and_telco_highlights()
    build_titanic_and_student_highlights()
    print("Generated Data-Science-Journey charts cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
