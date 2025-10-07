from importlib import import_module as _im

# Re-export core application modules from app package for compatibility
use_cases = _im("app.application.core.use_cases")
ports = _im("app.application.core.ports")

__all__ = ["use_cases", "ports"]
