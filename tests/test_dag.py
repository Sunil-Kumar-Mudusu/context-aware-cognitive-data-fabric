import pytest
from fabric.pipeline.dag import PipelineDAG
from fabric.pipeline.stage import PipelineStage


async def noop(ctx, inputs):
    return {}


def test_execution_order_linear():
    dag = PipelineDAG("linear")
    dag.add_stage(PipelineStage("a", noop))
    dag.add_stage(PipelineStage("b", noop, depends_on=["a"]))
    dag.add_stage(PipelineStage("c", noop, depends_on=["b"]))
    order = dag.execution_order()
    assert order.index("a") < order.index("b") < order.index("c")


def test_cycle_raises():
    dag = PipelineDAG("cyclic")
    dag.add_stage(PipelineStage("x", noop))
    dag.add_stage(PipelineStage("y", noop, depends_on=["x"]))
    with pytest.raises(ValueError, match="cycle"):
        dag.add_stage(PipelineStage("x", noop, depends_on=["y"]))


def test_decorator_registers_stage():
    dag = PipelineDAG("decorated")

    @dag.stage("fetch")
    async def fetch(ctx, inputs):
        return {"data": 1}

    @dag.stage("process", depends_on=["fetch"])
    async def process(ctx, inputs):
        return {"out": inputs["fetch"]["data"] * 2}

    assert "fetch" in dag.execution_order()
    assert "process" in dag.execution_order()
