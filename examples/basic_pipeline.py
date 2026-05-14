"""
Demonstrates a simple three-stage pipeline: fetch → clean → summarise.
Run with:  python examples/basic_pipeline.py
"""
import asyncio

from fabric import CognitiveFabric, ContextFrame
from fabric.pipeline import PipelineDAG

SAMPLE_TEXT = "  The quick brown fox jumps over the lazy dog.  "


async def main() -> None:
    fabric = CognitiveFabric()

    dag = PipelineDAG("text_pipeline")

    @dag.stage("fetch")
    async def fetch(ctx: ContextFrame, inputs: dict) -> dict:
        return {"raw": SAMPLE_TEXT}

    @dag.stage("clean", depends_on=["fetch"])
    async def clean(ctx: ContextFrame, inputs: dict) -> dict:
        return {"text": inputs["fetch"]["raw"].strip()}

    @dag.stage("summarise", depends_on=["clean"])
    async def summarise(ctx: ContextFrame, inputs: dict) -> dict:
        text = inputs["clean"]["text"]
        return {"word_count": len(text.split()), "preview": text[:40]}

    ctx = ContextFrame(user="demo_user", intent="summarise text", domain="nlp")
    results = await fabric.run(dag, ctx)

    for name, result in results.items():
        print(f"[{name}] {result.output}")


if __name__ == "__main__":
    asyncio.run(main())
