from __future__ import annotations

from fabric.core.context import ContextFrame


class ContextReasoner:
    """Rule-based reasoner that enriches a ContextFrame before routing."""

    def __init__(self) -> None:
        self._rules: list[tuple[str, list[str], list[str]]] = []

    def add_rule(self, domain: str, intent_keywords: list[str], infer_tags: list[str]) -> None:
        """Infer `infer_tags` when domain matches and intent contains any keyword."""
        self._rules.append((domain, intent_keywords, infer_tags))

    def reason(self, ctx: ContextFrame) -> ContextFrame:
        for domain, keywords, tags in self._rules:
            if ctx.domain == domain and any(kw in ctx.intent for kw in keywords):
                ctx = ctx.with_tag(*tags)
        return ctx
