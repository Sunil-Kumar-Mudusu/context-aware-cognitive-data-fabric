from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable

from fabric.core.context import ContextFrame

StageFn = Callable[["ContextFrame", dict[str, Any]], Awaitable[Any]]


@dataclass
class PipelineStage:
    name: str
    fn: StageFn
    depends_on: list[str] = field(default_factory=list)


@dataclass
class StageResult:
    stage: str
    output: Any
    error: Exception | None = None

    @property
    def ok(self) -> bool:
        return self.error is None
