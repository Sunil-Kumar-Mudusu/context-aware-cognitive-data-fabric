from __future__ import annotations

from typing import Any, Callable
from fabric.core.context import ContextFrame
from fabric.utils.logging import get_logger

logger = get_logger(__name__)

SourceFn = Callable[[ContextFrame], Any]


class DataSourceRegistry:
    """Pluggable registry mapping source names to fetch callables."""

    def __init__(self) -> None:
        self._sources: dict[str, SourceFn] = {}

    def register(self, name: str, fn: SourceFn) -> None:
        if name in self._sources:
            logger.warning("Overwriting existing source: %s", name)
        self._sources[name] = fn
        logger.info("Registered source: %s", name)

    def fetch(self, name: str, ctx: ContextFrame) -> Any:
        if name not in self._sources:
            raise KeyError(f"Unknown data source: {name!r}")
        return self._sources[name](ctx)

    @property
    def sources(self) -> list[str]:
        return list(self._sources)
