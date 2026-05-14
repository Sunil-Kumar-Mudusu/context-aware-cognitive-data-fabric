from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from pydantic import BaseModel, Field


class ContextFrame(BaseModel):
    """Captures the full context surrounding a data request."""

    user: str
    intent: str
    domain: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    tags: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)

    def with_tag(self, *tags: str) -> "ContextFrame":
        return self.model_copy(update={"tags": list(set(self.tags) | set(tags))})

    def with_meta(self, **kwargs: Any) -> "ContextFrame":
        return self.model_copy(update={"metadata": {**self.metadata, **kwargs}})
