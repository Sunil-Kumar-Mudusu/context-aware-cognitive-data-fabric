from __future__ import annotations

from fabric.cognitive.reasoner import ContextReasoner
from fabric.core.context import ContextFrame
from fabric.core.registry import DataSourceRegistry
from fabric.core.router import ContextualRouter
from fabric.utils.logging import get_logger

logger = get_logger(__name__)


class CognitiveLayer:
    """
    Coordinates reasoning → routing → retrieval.

    Given a ContextFrame, it enriches it via the reasoner, resolves the
    target source via the router, then fetches from the registry.
    """

    def __init__(
        self,
        registry: DataSourceRegistry,
        router: ContextualRouter,
        reasoner: ContextReasoner | None = None,
    ) -> None:
        self.registry = registry
        self.router = router
        self.reasoner = reasoner or ContextReasoner()

    def process(self, ctx: ContextFrame) -> tuple[ContextFrame, object]:
        enriched = self.reasoner.reason(ctx)
        source = self.router.route(enriched)
        logger.info("Fetching source %r for user=%r intent=%r", source, ctx.user, ctx.intent)
        data = self.registry.fetch(source, enriched)
        return enriched, data
