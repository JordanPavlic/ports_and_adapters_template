from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any, Protocol, runtime_checkable

Params = Mapping[str, Any] | Sequence[Any] | None


@runtime_checkable
class SQLGateway(Protocol):
    """Lightweight SQL gateway protocol independent of the app's ports.

    Implementations can be backed by sqlite3, psycopg, mysql, etc. Adapters/ports
    can depend on this protocol without coupling to a specific driver.
    """

    def execute(self, sql: str, params: Params = None) -> int:
        """Execute a DML statement and return affected row count."""
        ...

    def query(self, sql: str, params: Params = None) -> list[dict[str, Any]]:
        """Execute a SELECT and return rows as list of dicts."""
        ...

    def close(self) -> None:
        """Close any underlying connections/resources."""
        ...
