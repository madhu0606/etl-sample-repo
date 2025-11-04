import sys
from infra.container import Container
from core.config_loader import ConfigLoader
from core.pipeline_loader import load_pipeline
from core.logger import get_logger

def main():
    pipeline_file = sys.argv[1] if len(sys.argv)>1 else "customer_pipeline.yaml"
    config_loader = ConfigLoader()
    pipeline_conf = config_loader.load(f"pipelines/{pipeline_file}")
    pipeline = load_pipeline(pipeline_conf, config_loader)
    container = Container()
    ctx = container.context()
    ctx.logger = get_logger()
    ctx.logger.info("Starting pipeline: " + pipeline.name)
    pipeline.run(ctx)
    ctx.logger.info("Completed pipeline: " + pipeline.name)

if __name__ == "__main__":
    main()
