import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "wildex.db"


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn

def init_db():
    with get_conn() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS wild (
                region      TEXT NOT NULL,
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                type        TEXT,
                description TEXT,
                PRIMARY KEY (region, id)
            );

            CREATE TABLE IF NOT EXISTS journal (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                time        TEXT NOT NULL,
                title       TEXT NOT NULL,
                description TEXT
            );
        """)

def get_wild_regions():
    with get_conn() as conn:
        rows = conn.execute("SELECT DISTINCT region FROM wild ORDER BY region")
        return [r["region"] for r in rows]


def get_wild_grouped():
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM wild ORDER BY region, id")
        grouped = {}

        for r in rows:
            grouped.setdefault(r["region"],[]).append(dict(r))
        
        return grouped




def wild_by_id(region, wid):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM wild WHERE region = ? AND id = ?", (region, wid)
        ).fetchone()
        return dict(row) if row else None


def get_journal():
    with get_conn() as conn:        
        raw_journals = conn.execute("SELECT * FROM journal ORDER BY id")
        journals = []

        for j in raw_journals:
            journals.append(dict(j))

        return journals
