import sqlite3

# The blueprint for the database: two tables, videos and notes.
SCHEMA = """
CREATE TABLE IF NOT EXISTS videos (
    id TEXT PRIMARY KEY,
    url TEXT NOT NULL,
    title TEXT,
    channel TEXT,
    duration_sec INTEGER,
    added_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT REFERENCES videos(id),
    body TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
"""


def connect(path="vault.db"):
    """Open the database (creating it if needed) and make sure the tables exist."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def add_video(conn, info):
    """Save one video to the database. Does nothing if it's already there."""
    conn.execute(
        "INSERT OR IGNORE INTO videos (id, url, title, channel, duration_sec) "
        "VALUES (?, ?, ?, ?, ?)",
        (info["id"], info["url"], info["title"], info["channel"], info["duration_sec"]),
    )
    conn.commit()


def get_video(conn, video_id):
    """Look up one video by its YouTube id. Returns the row, or None if not found."""
    return conn.execute(
        "SELECT * FROM videos WHERE id = ?",
        (video_id,),
    ).fetchone()


if __name__ == "__main__":
    conn = connect(":memory:")
    add_video(conn, {"id": "abc123", "url": "https://youtu.be/abc123",
                     "title": "Test", "channel": "Me", "duration_sec": 60})
    print(dict(get_video(conn, "abc123")))


def add_video(conn, info):
     """Save one video to the database. Does nothing if it's already there."""
    conn.execute(
        "INSERT OR IGNORE INTO videos (id, url, title, channel, duration_sec) "
        "VALUES (?, ?, ?, ?, ?)",
        (info["id"], info["url"], info["title"], info["channel"], info["duration_sec"]),
    )
    conn.commit()

def get_video(conn, video_id):
    """Look up one video by its YouTube id. Returns the row, or None if not found."""
    return conn.execute(
        "SELECT * FROM videos WHERE id = ?",
        (video_id,),   
    ).fetchone()


if __name__ == "__main__":
    conn = connect(":memory:")
    add_video(conn, {"id": "abc123", "url": "https://youtu.be/abc123",
                     "title": "Test", "channel": "Me", "duration_sec": 60})
    print(dict(get_video(conn, "abc123")))