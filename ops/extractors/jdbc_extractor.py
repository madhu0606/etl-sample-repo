from core.operator import Operator
from pyspark.sql import DataFrame

class JdbcExtractor(Operator):
    def __init__(self, name, url=None, table=None, user=None, password=None, driver=None, query=None, options=None, **_):
        super().__init__(name)
        self.url = url
        self.table = table
        self.user = user
        self.password = password
        self.driver = driver or "com.microsoft.sqlserver.jdbc.SQLServerDriver"
        self.query = query
        self.options = options or {}

    def execute(self, ctx, df: DataFrame = None) -> DataFrame:
        spark = ctx.spark
        jdbc_opts = {
            "url": self.url,
            "driver": self.driver,
            "user": self.user,
            "password": self.password,
        }
        if self.table:
            jdbc_opts["dbtable"] = self.table
        if self.query:
            jdbc_opts["query"] = self.query
        jdbc_opts.update(self.options)
        ctx.logger.info(f"Reading from JDBC table/query: {self.table or self.query}")
        df = spark.read.format("jdbc").options(**jdbc_opts).load()
        if ctx.metadata:
            ctx.metadata.track_read(self.name, df.schema)
        return df
