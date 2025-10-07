import sqlite3
from typing import Any

from gateways.sql import SQLGateway


class SQLiteGateway:
    def __init__(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.row_factory = sqlite3.Row

    def execute(self, sql: str, params=None) -> int:
        cur = self.conn.execute(sql, params or [])
        self.conn.commit()
        return cur.rowcount

    def query(self, sql: str, params=None) -> list[dict[str, Any]]:
        cur = self.conn.execute(sql, params or [])
        rows = [dict(r) for r in cur.fetchall()]
        return rows

    def close(self) -> None:
        self.conn.close()


def test_sql_gateway_protocol_and_basic_ops():
    gw: SQLGateway = SQLiteGateway()  # type: ignore[assignment]
    gw.execute("create table t(id integer primary key, name text)")
    assert gw.execute("insert into t(name) values (?)", ("alice",)) == 1
    assert gw.execute("insert into t(name) values (?)", ("bob",)) == 1

    rows = gw.query("select * from t where name like ?", ("a%",))
    assert rows == [{"id": 1, "name": "alice"}]
    gw.close()
