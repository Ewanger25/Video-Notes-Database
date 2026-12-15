import click
from datetime import datetime
from vault.db import connect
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

def list_videos(conn, limit=20):
    """Show the most recently added videos"""
    return conn.execute(
        "SELECT * FROM videos ORDER BY added_at DESC LIMIT ?",
        (limit,),
    ).fetchall()

def add_note(conn, video_id, body):
    """Save notes to the database"""
    cursor = conn.execute(
       "INSERT INTO notes(video_id, body)" 
       "VALUES (?, ?)", 
       (video_id, body),
    )
    conn.commit()
    return cursor.lastrowid

def get_notes(conn, video_id): 
    """Look up all notes by its YouTube i
    d. """
    return conn.execute(
        "SELECT * FROM notes WHERE video_id = ? ORDER BY created_at",
        (video_id,),
    ).fetchall()

def update_note(conn, notes_id, new_body):
    conn.execute(
        "UPDATE notes SET body = ? WHERE id = ?",
        (new_body, notes_id)
    )
    conn.commit()

def delete_note(conn, notes_id):
    conn.execute(
        "DELETE FROM notes WHERE id = ?",
        (notes_id,)
    )
    conn.commit()

def delete_video(conn, video_id):
    conn.execute(
        "DELETE FROM notes WHERE video_id = ?",
        (video_id,)
    )
    conn.execute(
        "DELETE FROM videos WHERE id = ?",
        (video_id,)
    )
    conn.commit()

if __name__ == "__main__":
    conn = connect(":memory:")
    add_video(conn, {"id": "abc123", "url": "https://youtu.be/abc123",
                     "title": "Test", "channel": "Me", "duration_sec": 60})
    print(dict(get_video(conn, "abc123")))

    for row in list_videos(conn):
        print(row["title"])

    note_id = add_note(conn, "abc123", "first note")
    print(note_id)

    add_note(conn, "abc123", "second note")
    for note in get_notes(conn, "abc123"):
        print(note["body"])

    update_note(conn, note_id, "edited")
    for note in get_notes(conn, "abc123"):
        print(note["body"])

    delete_note(conn, note_id)
    for note in get_notes(conn, "abc123"):
        print(note["body"])