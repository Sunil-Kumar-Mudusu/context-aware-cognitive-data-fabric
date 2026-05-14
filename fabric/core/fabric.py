from __future__ import annotations

from fabric.cognitive.layer import CognitiveLayer
from fabric.cognitive.reasoner import ContextReasoner
from fabric.core.context import ContextFrame
from fabric.core.registry import DataSourceRegistry
from fabric.core.router import ContextualRouter
from fabric.pipeline.dag import PipelineDAG
from fabric.pipeline.runner import PipelineRunner
from fabric.pipeline.stage import StageResult
from fabric.utils.logging import get_logger

logger = get_logger(__name__)


class CognitiveFabric:
    """
    Top-level facade for the Context-Aware Cognitive Data Fabric.

    Wires together the registry, router, cognitive layer, and pipeline runner
    so callers interact with a single entry point.
    """

    def __init__(self) -> None:
        self.registry = DataSourceRegistry()
        self.router = ContextualRouter()
        self.reasoner = ContextReasoner()
        self.cognitive = CognitiveLayer(self.registry, self.router, self.reasoner)
        self._runner = PipelineRunner()

    def fetch(self, ctx: ContextFrame) -> object:
        """Run context through the cognitive layer and return the fetched data."""
        _, data = self.cognitive.process(ctx)
        return data

    async def run(
        self, dag: PipelineDAG, ctx: ContextFrame
    ) -> dict[str, StageResult]:
        """Execute a pipeline DAG with the given context."""
        return await self._runner.run(dag, ctx)
