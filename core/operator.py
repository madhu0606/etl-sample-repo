from abc import ABC, abstractmethod
from pyspark.sql import DataFrame

class Operator(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def execute(self, ctx, df: DataFrame | None = None) -> DataFrame | None:
        pass
