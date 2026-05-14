from __future__ import annotations

import anyio

from fabric.core.context import ContextFrame
from fabric.pipeline.dag import PipelineDAG
from fabric.pipeline.stage import StageResult
from fabric.utils.logging import get_logger

logger = get_logger(__name__)


class PipelineRunner:
    """Executes a PipelineDAG asynchronously, respecting stage dependencies."""

    async def run(self, dag: PipelineDAG, ctx: ContextFrame) -> dict[str, StageResult]:
        results: dict[str, StageResult] = {}
        order = dag.execution_order()
        logger.info("Starting pipeline %r (%d stages)", dag.name, len(order))

        for stage_name in order:
            stage = dag.get_stage(stage_name)
            inputs = {dep: results[dep].output for dep in stage.depends_on}

            logger.info("Running stage: %s", stage_name)
            try:
                output = await stage.fn(ctx, inputs)
                results[stage_name] = StageResult(stage=stage_name, output=output)
            except Exception as exc:
                logger.error("Stage %r failed: %s", stage_name, exc)
                results[stage_name] = StageResult(stage=stage_name, output=None, error=exc)
                break

        logger.info("Pipeline %r finished", dag.name)
        return results
