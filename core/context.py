from typing import Any, Dict
from pyspark.sql import SparkSession

class Context:
    def __init__(self, spark: SparkSession, config: Dict[str, Any], metadata_client=None, logger=None):
        self.spark = spark
        self.config = config
        self.metadata = metadata_client
        self.logger = logger
