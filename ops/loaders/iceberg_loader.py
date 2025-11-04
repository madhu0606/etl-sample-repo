from core.operator import Operator
from pyspark.sql import DataFrame

class IcebergLoader(Operator):
    def __init__(self, name, table=None, mode="append", catalog=None, options=None, **_):
        super().__init__(name)
        self.table = table
        self.mode = mode
        self.catalog = catalog
        self.options = options or {}

    def execute(self, ctx, df: DataFrame) -> DataFrame:
        ctx.logger.info(f"Writing to Iceberg table {self.table}")
        df.writeTo(self.table).option("write-format", "parquet").mode(self.mode).save()
        if ctx.metadata:
            ctx.metadata.track_write(self.table, df.schema)
        return df
