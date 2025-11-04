class MetadataClient:
    def __init__(self, endpoint: str = None):
        self.endpoint = endpoint

    def track_read(self, name, schema):
        # TODO: integrate with OpenLineage / Marquez
        print(f"metadata: read {name}")

    def track_write(self, name, schema):
        print(f"metadata: write {name}")
