# ====================================================================
# ⚙️ تخزين إعدادات نظام الألعاب (روم الألعاب لكل سيرفر) - games_config.db
# ====================================================================

import sqlite3

DB_PATH = "games_config.db"


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS games_config (
            guild_id INTEGER PRIMARY KEY,
            channel_id INTEGER
        )
    ''')
    conn.commit()
    return conn


def set_channel(guild_id: int, channel_id: int):
    conn = _connect()
    conn.execute('''
        INSERT INTO games_config (guild_id, channel_id)
        VALUES (?, ?)
        ON CONFLICT(guild_id) DO UPDATE SET channel_id = excluded.channel_id
    ''', (guild_id, channel_id))
    conn.commit()
    conn.close()


def get_channel(guild_id: int):
    conn = _connect()
    cur = conn.execute("SELECT channel_id FROM games_config WHERE guild_id = ?", (guild_id,))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None
