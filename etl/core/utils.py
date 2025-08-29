import pandas as pd


def safe_cast(df: pd.DataFrame, casts: dict) -> pd.DataFrame:
    for col, typ in casts.items():
        if col not in df.columns:
            continue
        if typ in ("int", "int64"):
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
        elif typ in ("float", "float64"):
            df[col] = pd.to_numeric(df[col], errors="coerce")
        elif typ in ("str", "string"):
            df[col] = df[col].astype("string")
        elif typ in ("bool", "boolean"):
            df[col] = df[col].astype("boolean")
        elif typ in ("datetime", "timestamp"):
            df[col] = pd.to_datetime(df[col], errors="coerce", utc=True)
    return df
