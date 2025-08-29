# etl/extractors/parquet_extractor.py
import pandas as pd
from ..core.base import Extractor
from ..core.registry import register_extractor


@register_extractor("parquet")
class ParquetExtractor(Extractor):
    def extract(self, config: dict) -> pd.DataFrame:
        path = config["path"]
        return pd.read_parquet(path)
