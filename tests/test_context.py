from fabric.core.context import ContextFrame


def test_context_defaults():
    ctx = ContextFrame(user="alice", intent="search", domain="finance")
    assert ctx.user == "alice"
    assert ctx.tags == []
    assert ctx.metadata == {}


def test_with_tag_immutable():
    ctx = ContextFrame(user="alice", intent="search", domain="finance")
    ctx2 = ctx.with_tag("realtime", "equity")
    assert "realtime" in ctx2.tags
    assert ctx.tags == []


def test_with_meta():
    ctx = ContextFrame(user="bob", intent="fetch", domain="risk")
    ctx2 = ctx.with_meta(priority=1, region="us-east")
    assert ctx2.metadata["priority"] == 1
    assert ctx.metadata == {}
