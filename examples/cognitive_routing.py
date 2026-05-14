"""
Demonstrates context-aware routing:
  - Requests tagged 'realtime' are routed to a live feed source.
  - Everything else falls back to a historical archive.

Run with:  python examples/cognitive_routing.py
"""
from fabric import CognitiveFabric, ContextFrame


def main() -> None:
    fabric = CognitiveFabric()

    fabric.registry.register("live_feed", lambda ctx: {"price": 142.5, "source": "live"})
    fabric.registry.register("archive", lambda ctx: {"price": 138.0, "source": "archive"})

    fabric.reasoner.add_rule(
        domain="finance",
        intent_keywords=["latest", "realtime", "now"],
        infer_tags=["realtime"],
    )

    fabric.router.add_rule(tags=["realtime"], target="live_feed")
    fabric.router._default = "archive"

    live_ctx = ContextFrame(user="trader", intent="get latest price", domain="finance")
    hist_ctx = ContextFrame(user="analyst", intent="historical analysis", domain="finance")

    print("Live request  →", fabric.fetch(live_ctx))
    print("Hist request  →", fabric.fetch(hist_ctx))


if __name__ == "__main__":
    main()
