import yaml
from pathlib import Path

class ConfigLoader:
    def __init__(self, base_dir="conf"):
        self.base_dir = Path(base_dir)
        self.cache = {}

    def load(self, rel_path: str):
        path = self.base_dir / rel_path
        if rel_path not in self.cache:
            with open(path, "r") as f:
                self.cache[rel_path] = yaml.safe_load(f)
        return self.cache[rel_path]

    def resolve_ref(self, feed_path: str, ref_path: str):
        feed_conf = self.load(feed_path)
        node = feed_conf["feed"]
        for part in ref_path.split("."):
            if isinstance(node, dict) and part in node:
                node = node[part]
            else:
                node = next((t for t in node if t.get("name")==part), node)
        return node
