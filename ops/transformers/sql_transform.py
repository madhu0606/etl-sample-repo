from core.operator import Operator
import duckdb
from pyspark.sql import DataFrame

class SqlTransform(Operator):
    def __init__(self, name, sql_file=None, validate=True, sample_size=10000, **_):
        super().__init__(name)
        self.sql_file = sql_file
        self.validate = validate
        self.sample_size = sample_size

    def execute(self, ctx, df: DataFrame) -> DataFrame:
        ctx.logger.info(f"Applying SQL Transform from {self.sql_file}")
        sql_path = f"conf/{self.sql_file}"
        with open(sql_path, "r") as f:
            sql = f.read()

        if self.validate:
            ctx.logger.info(f"Validating SQL using DuckDB (sample_size={self.sample_size})")
            sample_pdf = df.limit(self.sample_size).toPandas()
            con = duckdb.connect()
            con.register("input", sample_pdf)
            try:
                con.execute(sql).df()
            finally:
                try:
                    con.unregister("input")
                except Exception:
                    pass
                con.close()

        df.createOrReplaceTempView("input")
        result = ctx.spark.sql(sql)
        ctx.logger.info("SQL transform executed on Spark")
        return result
