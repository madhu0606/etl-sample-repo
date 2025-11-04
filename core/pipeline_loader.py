import importlib
from core.pipeline import Pipeline

_operator_locations = ["ops.extractors", "ops.transformers", "ops.loaders"]

def _resolve_operator_class(type_name: str):
    for pkg in _operator_locations:
        try:
            module = importlib.import_module(f"{pkg}.{type_name.lower()}")
            return getattr(module, type_name)
        except Exception:
            continue
    raise ValueError(f"Operator {type_name} not found")

def load_pipeline(pipeline_yaml, config_loader):
    feed_path = pipeline_yaml["pipeline"]["feed_ref"]
    steps = []
    for step_conf in pipeline_yaml["pipeline"]["steps"]:
        cls = _resolve_operator_class(step_conf["type"])
        params = {}
        if "ref" in step_conf:
            params.update(config_loader.resolve_ref(feed_path, step_conf["ref"]))
        if "params" in step_conf:
            params.update(step_conf["params"])
        step = cls(step_conf["name"], **params)
        steps.append(step)
    return Pipeline(pipeline_yaml["pipeline"]["name"], steps)
