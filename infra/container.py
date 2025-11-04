from dependency_injector import containers, providers
from pyspark.sql import SparkSession
from core.config_loader import ConfigLoader
from metadata.metadata_client import MetadataClient
import logging

class Container(containers.DeclarativeContainer):
    config_loader = providers.Singleton(ConfigLoader, base_dir="conf")

    app_config = providers.Resource(lambda loader: loader.load("app.yaml"), config_loader)

    spark = providers.Singleton(
        lambda cfg: (
            SparkSession.builder
            .appName(cfg["app"]["name"])
            .config("spark.sql.adaptive.enabled", cfg["spark"]["config"].get("spark.sql.adaptive.enabled", True))
            .config("spark.sql.shuffle.partitions", cfg["spark"]["config"].get("spark.sql.shuffle.partitions", 200))
            .config("spark.default.parallelism", cfg["spark"]["config"].get("spark.default.parallelism", 200))
            .getOrCreate()
        ),
        app_config
    )

    metadata_client = providers.Singleton(MetadataClient, endpoint=providers.Callable(lambda cfg: cfg["metadata"]["endpoint"], app_config))

    logger = providers.Singleton(lambda: logging.getLogger("abinitio-starter"))

    context = providers.Factory(
        lambda s, cfg, m, l: __import__("core.context").context.Context(s, cfg, metadata_client=m, logger=l),
        spark, app_config, metadata_client, logger
    )
