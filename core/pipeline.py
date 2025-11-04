from typing import List
from core.operator import Operator

class Pipeline:
    def __init__(self, name: str, steps: List[Operator]):
        self.name = name
        self.steps = steps

    def run(self, ctx):
        df = None
        for step in self.steps:
            ctx.logger.info(f"running step: {step.name}")
            df = step.execute(ctx, df)
        return df
