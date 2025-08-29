import pandas as pd
from ..core.base import Extractor
from ..core.registry import register_extractor


@register_extractor("csv")
class CSVExtractor(Extractor):
    def extract(self, config: dict) -> pd.DataFrame:
        path = config["path"]
        opts = config.get("options", {})

        return pd.read_csv(
            path,
            dtype_backend="pyarrow",
            on_bad_lines=opts.get("on_bad_lines", "skip"),
            quotechar=opts.get("quotechar", '"'),
            escapechar=opts.get("escapechar"),
            encoding=opts.get("encoding", "utf-8"),
        )
