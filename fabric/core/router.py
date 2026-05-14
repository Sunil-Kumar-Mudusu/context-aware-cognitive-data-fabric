from __future__ import annotations

from fabric.core.context import ContextFrame
from fabric.utils.logging import get_logger

logger = get_logger(__name__)

RouteRule = tuple[set[str], str]  # (required_tags, target_source)


class ContextualRouter:
    """Routes a ContextFrame to a data source based on tag rules."""

    def __init__(self, default: str | None = None) -> None:
        self._rules: list[RouteRule] = []
        self._default = default

    def add_rule(self, tags: list[str], target: str) -> None:
        self._rules.append((set(tags), target))

    def route(self, ctx: ContextFrame) -> str:
        ctx_tags = set(ctx.tags)
        for required_tags, target in self._rules:
            if required_tags.issubset(ctx_tags):
                logger.debug("Routed to %r via tags %s", target, required_tags)
                return target
        if self._default:
            logger.debug("No rule matched; using default source %r", self._default)
            return self._default
        raise ValueError(f"No routing rule matched context tags: {ctx.tags}")
