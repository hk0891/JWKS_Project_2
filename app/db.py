import sqlite3

DB_FILE = "totally_not_my_privateKeys.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS keys(
    kid INTEGER PRIMARY KEY AUTOINCREMENT,
    key BLOB NOT NULL,
    exp INTEGER NOT NULL
)
"""

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    conn.execute(CREATE_TABLE_SQL)
    conn.commit()
    conn.close()

def insert_key(private_key_pem, exp):
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO keys (key, exp) VALUES (?, ?)",
        (private_key_pem, exp)
    )
    conn.commit()
    kid = cursor.lastrowid
    conn.close()
    return kid

def get_valid_key(now):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM keys WHERE exp > ? LIMIT 1",
        (now,)
    ).fetchone()
    conn.close()
    return row

def get_expired_key(now):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM keys WHERE exp <= ? LIMIT 1",
        (now,)
    ).fetchone()
    conn.close()
    return row

def get_all_valid_keys(now):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM keys WHERE exp > ?",
        (now,)
    ).fetchall()
    conn.close()
    return rows
