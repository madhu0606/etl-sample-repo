# AbInitio Replacement — Complete Starter (DuckDB + PySpark + Nessie Iceberg + Helm)

This repository is a complete starter for converting AbInitio-like graphs to PySpark pipelines.
Features:
- YAML-per-feed config pattern (conf/feeds/*.yaml)
- SQL-based business rules (conf/business_rules/*.sql)
- DuckDB validation for rules (local samples)
- PySpark production execution (Spark SQL, writeTo Iceberg via Nessie catalog)
- Dependency injection via dependency-injector
- OpenShift SparkApplication example and Helm chart
- Unit tests (pytest) demonstrating operator behavior

Run a pipeline (locally for dev):
`python jobs/run_pipeline.py conf/pipelines/customer_pipeline.yaml`
