# ====================================================================
# 🏆 مخزن نقاط مشترك بين نظام الرسائل ونظام الألعاب (points.db)
# ====================================================================

import sqlite3

DB_PATH = "points.db"


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS points (
            guild_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            points INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY (guild_id, user_id)
        )
    ''')
    conn.commit()
    return conn


def add_points(guild_id: int, user_id: int, amount: int):
    conn = _connect()
    conn.execute('''
        INSERT INTO points (guild_id, user_id, points)
        VALUES (?, ?, ?)
        ON CONFLICT(guild_id, user_id) DO UPDATE SET points = points + excluded.points
    ''', (guild_id, user_id, amount))
    conn.commit()
    conn.close()


def get_points(guild_id: int, user_id: int) -> int:
    conn = _connect()
    cur = conn.execute("SELECT points FROM points WHERE guild_id = ? AND user_id = ?", (guild_id, user_id))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else 0


def get_leaderboard(guild_id: int, limit: int = 10):
    conn = _connect()
    cur = conn.execute(
        "SELECT user_id, points FROM points WHERE guild_id = ? ORDER BY points DESC LIMIT ?",
        (guild_id, limit)
    )
    rows = cur.fetchall()
    conn.close()
    return rows
