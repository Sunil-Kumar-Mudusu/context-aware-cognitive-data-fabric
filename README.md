# Context-Aware Cognitive Data Fabric

Reference implementation of **Context-Aware Cognitive Data Fabrics** for AI Pipeline Orchestration.

## Overview

A Cognitive Data Fabric is a unified data architecture that uses AI/ML to intelligently route, transform, and enrich data based on contextual understanding. This library provides:

- **Context Engine** — models the *who*, *what*, *when*, and *why* behind every data request
- **Cognitive Layer** — semantic similarity and rule-based reasoning to make routing decisions
- **Pipeline Orchestration** — DAG-based async runner for composing multi-stage AI pipelines
- **Data Source Registry** — pluggable registry for connecting heterogeneous data sources

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                  CognitiveFabric                     │
│                                                     │
│  ContextFrame ──► CognitiveLayer ──► ContextRouter  │
│                         │                           │
│                   DataSourceRegistry                │
└─────────────────────────┬───────────────────────────┘
                          │
              ┌───────────▼───────────┐
              │    PipelineRunner     │
              │                       │
              │  Stage → Stage → Stage│
              │      (DAG-based)      │
              └───────────────────────┘
```

## Quick Start

```bash
pip install -e ".[dev]"
```

```python
import asyncio
from fabric.core import CognitiveFabric, ContextFrame
from fabric.pipeline import PipelineDAG, PipelineStage

async def main():
    fabric = CognitiveFabric()

    # Register a data source
    fabric.registry.register("raw_text", lambda ctx: {"text": "Hello, world!"})

    # Build a pipeline
    dag = PipelineDAG("demo")

    @dag.stage("fetch")
    async def fetch(ctx: ContextFrame, inputs: dict) -> dict:
        return fabric.registry.fetch("raw_text", ctx)

    @dag.stage("transform", depends_on=["fetch"])
    async def transform(ctx: ContextFrame, inputs: dict) -> dict:
        text = inputs["fetch"]["text"]
        return {"result": text.upper()}

    ctx = ContextFrame(user="analyst", intent="demo", domain="text")
    result = await fabric.run(dag, ctx)
    print(result)

asyncio.run(main())
```

## Project Structure

```
fabric/
├── core/           # Fabric engine, context model, router, registry
├── cognitive/      # AI reasoning and semantic routing layer
├── pipeline/       # DAG definition, stages, async runner
└── utils/          # Shared utilities
examples/           # Runnable demos
tests/              # Unit tests
```

## Running Tests

```bash
pytest tests/ -v
```
