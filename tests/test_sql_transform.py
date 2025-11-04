import pytest
from pyspark.sql import SparkSession
from ops.transformers.sql_transform import SqlTransform
from pyspark.sql import Row

@pytest.fixture(scope="module")
def spark():
    spark = SparkSession.builder.master("local[2]").appName("test").getOrCreate()
    yield spark
    spark.stop()

def test_sql_transform_basic(spark):
    rows = [Row(id=1, age=20, balance=100.0), Row(id=2, age=15, balance=-10.0)]
    df = spark.createDataFrame(rows)
    sql = "SELECT *, CASE WHEN age >= 18 THEN 'ADULT' ELSE 'MINOR' END AS age_group FROM input"
    with open("conf/business_rules/tmp_test.sql","w") as f:
        f.write(sql)
    op = SqlTransform("test_sql", sql_file="business_rules/tmp_test.sql", validate=False)
    class Ctx: pass
    ctx = Ctx()
    ctx.spark = spark
    ctx.logger = type("L",(),{"info":print})
    res = op.execute(ctx, df)
    vals = [r['age_group'] for r in res.select("age_group").collect()]
    assert set(vals) == {"ADULT","MINOR"}
