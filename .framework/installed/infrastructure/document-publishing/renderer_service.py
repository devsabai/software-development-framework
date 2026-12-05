"""DEC-072 source-only renderer selection; no implicit backend fallback.

Python rendering is intentionally deferred to actual use. This contract does
not declare diagrams rendered until a real adapter produces validated PNGs.
The optional legacy Node adapter is selected explicitly by the operator.
"""
from contextvars import ContextVar
from contextlib import contextmanager
import re

DEFAULT = "python"
RENDERERS = ("python", "nodejs")
CONTRACT_VERSION = "0.1.0"
PYTHON_ENGINE = "aisdf-python-diagram@0.1.0 (deferred)"
NODE_ENGINE = "mermaid@12.3.0 / puppeteer-core@25.19.0"
_selected = ContextVar("aisdf_diagram_renderer", default=DEFAULT)


def select(name=None):
    name = DEFAULT if name is None else name
    if name not in RENDERERS:
        raise ValueError("Unknown diagram renderer")
    _selected.set(name)
    return name


@contextmanager
def selection(name=None):
    name = DEFAULT if name is None else name
    if name not in RENDERERS:
        raise ValueError("Unknown diagram renderer")
    token = _selected.set(name)
    try:
        yield name
    finally:
        _selected.reset(token)


def provenance():
    name = _selected.get()
    return {"renderer": name, "contractVersion": CONTRACT_VERSION,
            "engine": PYTHON_ENGINE if name == "python" else NODE_ENGINE,
            "automaticFallback": False}


def python_adapter(ir, profile, *, blocks, allowed, sha):
    # Extension point: add real parser/layout/export implementation only
    # when a reviewed use case needs it. Never manufacture output or success.
    content = blocks(ir)
    diagrams = [{"id": b["id"], "sourceHash": sha(b["source"].encode("utf-8")),
                 "status": "pending",
                 "reason": ("Python diagram implementation deferred until real use"
                            if allowed(b["source"]) else "Unsupported or unsafe Mermaid syntax")}
                for b in content if b["kind"] == "diagram"]
    return {"blocks": content, "diagrams": diagrams, "images": {}, "browserVersion": None}


def render(ir, profile, *, blocks, allowed, sha, node_adapter):
    selected = provenance()
    if selected["renderer"] == "python":
        view = python_adapter(ir, profile, blocks=blocks, allowed=allowed, sha=sha)
    else:
        view = node_adapter(ir, profile)
    return {**view, "rendererProvenance": selected}
