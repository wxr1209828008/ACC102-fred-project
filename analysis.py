from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "outputs"


def create_summary_outputs(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    summary_stats = df[["gdp_yoy", "inflation_yoy", "unemployment_rate", "tbill_3m_rate"]].describe().round(2)
    corr = df[["gdp_yoy", "inflation_yoy", "unemployment_rate", "tbill_3m_rate"]].corr().round(3)

    annual = df.groupby("year", as_index=False).agg({
        "gdp_yoy": "mean",
        "inflation_yoy": "mean",
        "unemployment_rate": "mean",
        "tbill_3m_rate": "mean",
    }).round(2)

    latest = df.tail(8).copy()
    latest["date"] = latest["date"].astype(str)

    summary_stats.to_csv(OUTPUT_DIR / "summary_statistics.csv")
    corr.to_csv(OUTPUT_DIR / "correlation_matrix.csv")
    annual.to_csv(OUTPUT_DIR / "annual_summary.csv", index=False)
    latest.to_csv(OUTPUT_DIR / "latest_quarters_preview.csv", index=False)

    key_findings = [
        "1. US real GDP growth weakened sharply during the 2020 pandemic shock and then recovered strongly in 2021.",
        "2. Inflation accelerated materially from 2021 to 2023, which coincided with a steep rise in short-term interest rates.",
        "3. Unemployment spiked in 2020 but gradually returned to low levels after the reopening period.",
        "4. The combined view of growth, inflation, labour-market conditions, and interest rates provides a clearer business picture than any single metric.",
    ]
    (OUTPUT_DIR / "key_findings.txt").write_text("\n".join(key_findings))

    return {
        "summary_stats": summary_stats,
        "correlation": corr,
        "annual": annual,
        "latest": latest,
    }
