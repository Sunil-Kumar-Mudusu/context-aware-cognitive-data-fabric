import pytest
from fabric.core.context import ContextFrame
from fabric.pipeline.dag import PipelineDAG
from fabric.pipeline.runner import PipelineRunner


@pytest.fixture
def ctx():
    return ContextFrame(user="tester", intent="test", domain="unit")


@pytest.fixture
def runner():
    return PipelineRunner()


async def test_run_linear_pipeline(ctx, runner):
    dag = PipelineDAG("test_linear")

    @dag.stage("step1")
    async def step1(ctx, inputs):
        return {"value": 10}

    @dag.stage("step2", depends_on=["step1"])
    async def step2(ctx, inputs):
        return {"value": inputs["step1"]["value"] * 3}

    results = await runner.run(dag, ctx)
    assert results["step1"].ok
    assert results["step2"].output["value"] == 30


async def test_stage_failure_stops_pipeline(ctx, runner):
    dag = PipelineDAG("test_fail")

    @dag.stage("ok")
    async def ok_stage(ctx, inputs):
        return {"x": 1}

    @dag.stage("bad", depends_on=["ok"])
    async def bad_stage(ctx, inputs):
        raise RuntimeError("deliberate failure")

    @dag.stage("never", depends_on=["bad"])
    async def never(ctx, inputs):
        return {}

    results = await runner.run(dag, ctx)
    assert results["bad"].error is not None
    assert "never" not in results
