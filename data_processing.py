from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "cleaned"


def load_raw_data() -> dict[str, pd.DataFrame]:
    files = {
        "gdp": RAW_DIR / "gdp_quarterly.csv",
        "cpi": RAW_DIR / "cpi_monthly.csv",
        "unrate": RAW_DIR / "unrate_monthly.csv",
        "tbill": RAW_DIR / "tbill_monthly.csv",
    }
    data = {}
    for key, path in files.items():
        df = pd.read_csv(path, parse_dates=["date"])
        data[key] = df
    return data


def build_quarterly_dataset() -> pd.DataFrame:
    data = load_raw_data()
    gdp = data["gdp"].set_index("date")
    cpi_q = data["cpi"].set_index("date").resample("QS").mean()
    cpi_q["inflation_yoy"] = cpi_q["cpi_index"].pct_change(4) * 100
    un_q = data["unrate"].set_index("date").resample("QS").mean()
    tb_q = data["tbill"].set_index("date").resample("QS").mean()

    merged = gdp.join(cpi_q[["cpi_index", "inflation_yoy"]]).join(un_q).join(tb_q)
    merged["gdp_yoy"] = merged["real_gdp_billion_2017usd"].pct_change(4) * 100
    merged["year"] = merged.index.year
    merged["quarter"] = "Q" + merged.index.quarter.astype(str)
    merged = merged.reset_index()
    merged = merged[(merged["date"] >= "2011-01-01") & (merged["date"] <= "2025-10-01")].copy()
    return merged


def save_cleaned_dataset(df: pd.DataFrame) -> Path:
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    out = CLEAN_DIR / "us_macro_quarterly_fred_cleaned.csv"
    df.to_csv(out, index=False)
    return out
