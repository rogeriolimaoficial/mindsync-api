"""Camada de base de dados: SQLite (local) ou Postgres (se DATABASE_URL existir).

O resto do código usa sempre a mesma interface (conn.cursor(), read_df, insert_ignore),
com '?' nos parâmetros. Aqui trata-se das diferenças entre os dois motores.
"""
import os
import sqlite3

import pandas as pd

DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
SQLITE_FILE = os.environ.get("MINDSYNC_DB_FILE", "mindsync.db")
IS_PG = DATABASE_URL.startswith(("postgres://", "postgresql://"))

if IS_PG:
    import psycopg2
    import psycopg2.extras


def _q(sql: str) -> str:
    return sql.replace("?", "%s") if IS_PG else sql


class _Cur:
    def __init__(self, cur):
        self._c = cur

    def execute(self, sql, params=()):
        self._c.execute(_q(sql), params)
        return self

    def fetchone(self):
        return self._c.fetchone()

    def fetchall(self):
        return self._c.fetchall()


class Conn:
    def __init__(self, raw):
        self.raw = raw

    def cursor(self):
        return _Cur(self.raw.cursor())

    def execute(self, sql, params=()):
        return self.cursor().execute(sql, params)

    def commit(self):
        self.raw.commit()

    def close(self):
        self.raw.close()

    def read_df(self, sql, params=()):
        cur = self.cursor().execute(sql, params)
        cols = [d[0] for d in cur._c.description]
        return pd.DataFrame(cur.fetchall(), columns=cols)

    def insert_ignore(self, table: str, columns: list, rows: list) -> int:
        """Insere linhas ignorando duplicados (UNIQUE). Devolve quantas entraram."""
        cols = ", ".join(columns)
        if IS_PG:
            cur = self.raw.cursor()
            res = psycopg2.extras.execute_values(
                cur,
                f"INSERT INTO {table} ({cols}) VALUES %s ON CONFLICT DO NOTHING RETURNING 1",
                rows, fetch=True,
            )
            return len(res)
        marks = ",".join("?" * len(columns))
        before = self.raw.total_changes
        self.raw.executemany(f"INSERT OR IGNORE INTO {table} ({cols}) VALUES ({marks})", rows)
        return self.raw.total_changes - before


def get_conn() -> Conn:
    if IS_PG:
        return Conn(psycopg2.connect(DATABASE_URL, connect_timeout=15))
    raw = sqlite3.connect(SQLITE_FILE, timeout=10)
    raw.execute("PRAGMA journal_mode=WAL;")
    return Conn(raw)


def read_df(conn, sql, params=()):
    """Aceita a nossa Conn ou uma ligação sqlite3 normal (view_data.py)."""
    if isinstance(conn, Conn):
        return conn.read_df(sql, params)
    return pd.read_sql_query(sql, conn, params=params)
