# etl/extractors/db_extractor.py
import pandas as pd
from sqlalchemy import create_engine, text
from ..core.base import Extractor
from ..core.registry import register_extractor


@register_extractor("db")
class DBExtractor(Extractor):
    def extract(self, config: dict) -> pd.DataFrame:
        url = config["url"]  # e.g. postgresql+psycopg://user:pass@host:5432/db
        sql = config["sql"]  # SELECT ...
        engine = create_engine(url)
        with engine.begin() as conn:
            return pd.read_sql(text(sql), conn)
