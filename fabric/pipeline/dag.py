from __future__ import annotations

from typing import Any, Awaitable, Callable

import networkx as nx

from fabric.core.context import ContextFrame
from fabric.pipeline.stage import PipelineStage, StageFn


class PipelineDAG:
    """Directed acyclic graph of pipeline stages."""

    def __init__(self, name: str) -> None:
        self.name = name
        self._graph: nx.DiGraph = nx.DiGraph()
        self._stages: dict[str, PipelineStage] = {}

    def add_stage(self, stage: PipelineStage) -> None:
        self._stages[stage.name] = stage
        self._graph.add_node(stage.name)
        for dep in stage.depends_on:
            self._graph.add_edge(dep, stage.name)
        if not nx.is_directed_acyclic_graph(self._graph):
            raise ValueError(f"Adding stage {stage.name!r} creates a cycle")

    def stage(
        self, name: str, depends_on: list[str] | None = None
    ) -> Callable[[StageFn], StageFn]:
        """Decorator to register a stage function."""
        def decorator(fn: StageFn) -> StageFn:
            self.add_stage(PipelineStage(name=name, fn=fn, depends_on=depends_on or []))
            return fn
        return decorator

    def execution_order(self) -> list[str]:
        return list(nx.topological_sort(self._graph))

    def get_stage(self, name: str) -> PipelineStage:
        return self._stages[name]
