import click
from datetime import datetime

import json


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
