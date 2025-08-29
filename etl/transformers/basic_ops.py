import pandas as pd
from ..core.registry import register_transform
from ..core.utils import safe_cast


@register_transform("select")
def t_select(df: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    cols = cfg.get("columns", [])
    return df[cols] if cols else df


@register_transform('rename')
def t_rename(df: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    mapping = cfg.get("columns", {})
    return df.rename(columns=mapping)


@register_transform("cast")
def t_cast(df: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    casts = cfg.get("columns", {})
    return safe_cast(df, casts)


@register_transform("filter")
def t_filter(df: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    # Use pandas query syntax (e.g. "amount > 0 and country == 'PK'")
    expr = cfg.get("expr")
    if not expr:
        return df
    return df.query(expr, engine="python")


@register_transform("dedupe")
def t_dedupe(df: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    subset = cfg.get("subset") or []
    keep = cfg.get("keep", "last")
    return df.drop_duplicates(subset=subset, keep=keep)


@register_transform("compute")
def t_compute(df: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    name = cfg.get("name")
    expr = cfg.get("expr")
    if name and expr:
        df[name] = df.eval(expr, engine="python")
    return df
