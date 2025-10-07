from importlib import import_module as _im

inbound = _im("app.application.adapters.inbound")
outbound = _im("app.application.adapters.outbound")

__all__ = ["inbound", "outbound"]
