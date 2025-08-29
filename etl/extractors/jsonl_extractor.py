import pandas as pd
from ..core.base import Extractor
from ..core.registry import register_extractor


@register_extractor("jsonl")
class JSONLExtractor(Extractor):
    def extract(self, config: dict) -> pd.DataFrame:
        path = config["path"]
        return pd.read_json(path, lines=True)
