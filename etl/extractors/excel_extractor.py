import pandas as pd
from ..core.base import Extractor
from ..core.registry import register_extractor


@register_extractor("excel")
class ExcelExtractor(Extractor):
    def extract(self, config: dict) -> pd.DataFrame:
        path = config["path"]
        sheet = config.get("sheet")
        return pd.read_excel(path, sheet_name=sheet) if sheet else pd.read_excel(path)
