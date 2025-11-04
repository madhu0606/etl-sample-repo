from core.operator import Operator
from pyspark.sql import DataFrame
from pyspark.sql.functions import expr

class BusinessRulesTransform(Operator):
    """
    Legacy rule executor for YAML-specified rules.
    """
    def __init__(self, name, rules: dict = None, **_):
        super().__init__(name)
        self.rules = rules or {}

    def execute(self, ctx, df: DataFrame) -> DataFrame:
        ctx.logger.info(f"Applying business rules: {list(self.rules.keys())}")
        for rule_name, rule in self.rules.items():
            if rule.get("type") == "derive":
                target = rule["target"]
                expression = rule["expr"]
                df = df.withColumn(target, expr(expression))
            elif rule.get("type") == "map":
                target = rule["target"]
                mapping = rule.get("mapping", {})
                from pyspark.sql.functions import when, col, lit
                mapping_expr = None
                for k,v in mapping.items():
                    mapping_expr = when(col(target)==k, lit(v)).otherwise(mapping_expr)
                if mapping_expr is not None:
                    df = df.withColumn(target, mapping_expr)
        return df
