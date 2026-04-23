from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "outputs"


def _finish(fig, path: Path):
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def create_plots(df: pd.DataFrame) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["date"], df["gdp_yoy"], label="Real GDP YoY (%)")
    ax.plot(df["date"], df["inflation_yoy"], label="Inflation YoY (%)")
    ax.plot(df["date"], df["unemployment_rate"], label="Unemployment Rate (%)")
    ax.set_title("Core US Macroeconomic Trends (Quarterly, 2011-2025)")
    ax.set_xlabel("Date")
    ax.set_ylabel("Percent")
    ax.legend()
    ax.grid(alpha=0.3)
    _finish(fig, OUTPUT_DIR / "core_trends.png")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["date"], df["tbill_3m_rate"], label="3-Month T-Bill Rate (%)")
    ax.plot(df["date"], df["inflation_yoy"], label="Inflation YoY (%)")
    ax.set_title("Inflation and Short-Term Rates")
    ax.set_xlabel("Date")
    ax.set_ylabel("Percent")
    ax.legend()
    ax.grid(alpha=0.3)
    _finish(fig, OUTPUT_DIR / "interest_rates.png")

    corr = df[["gdp_yoy", "inflation_yoy", "unemployment_rate", "tbill_3m_rate"]].corr()
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    im = ax.imshow(corr, aspect="auto")
    ax.set_xticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(corr.index)))
    ax.set_yticklabels(corr.index)
    for i in range(len(corr.index)):
        for j in range(len(corr.columns)):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=9)
    ax.set_title("Correlation Heatmap")
    fig.colorbar(im, ax=ax, shrink=0.85)
    _finish(fig, OUTPUT_DIR / "correlation_heatmap.png")

    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    ax.scatter(df["inflation_yoy"], df["unemployment_rate"])
    ax.set_title("Inflation vs Unemployment")
    ax.set_xlabel("Inflation YoY (%)")
    ax.set_ylabel("Unemployment Rate (%)")
    ax.grid(alpha=0.3)
    _finish(fig, OUTPUT_DIR / "inflation_unemployment_scatter.png")
