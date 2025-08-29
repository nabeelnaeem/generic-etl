from abc import ABC, abstractmethod
import pandas as pd


class Extractor(ABC):
    @abstractmethod
    def extract(self, config: dict) -> pd.DataFrame:
        ...


class Transformer(ABC):
    @abstractmethod
    def transform(self, df: pd.DataFrame, config: dict) -> pd.DataFrame:
        ...


class Loader(ABC):
    @abstractmethod
    def load(self, df: pd.DataFrame, config: dict) -> None:
        ...
