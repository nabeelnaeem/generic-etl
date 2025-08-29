import pandas as pd
from ..core.base import Loader
from ..core.registry import register_loader


@register_loader("file")
class FileLoader(Loader):
    def load(self, df: pd.DataFrame, config: dict) -> None:
        path = config["path"]
        fmt = config.get("format", "csv")
        if fmt == "csv":
            df.to_csv(path, index=False)
        elif fmt == "parquet":
            df.to_parquet(path, index=False)
        else:
            raise ValueError(f"Unsupported Output Format: {fmt}")
