# Video Vault (Video-Notes-Database)

A Python command-line tool for saving YouTube videos I've watched, attaching notes to them, and searching them later. This is week 1 of my "one project a week" plan and a resume project.

**Definition of done:** a CLI where I paste a YouTube link, it saves the video's details, and I can add notes and search them later.

## How to work with me
- I'm learning. Do not write whole features for me. Let me write the code first, then review it, explain mistakes, and give hints. Fill-in-the-blank scaffolds are fine when I'm stuck.
- When I ask you to explain something, go line by line in plain language.
- Keep it simple. Standard library first; no new dependencies unless I ask.
- Remind me to run the code before committing.
- Commit messages: imperative, under ~50 chars (e.g. "Add search command").

## Environment
- macOS, zsh, VS Code
- Virtual env: `.venv` (activate with `source .venv/bin/activate`)
- Run modules from the repo root: `python -m vault.<module>`
- Quote YouTube URLs in the terminal (zsh treats `?` specially)
- Dependencies: yt-dlp, click, pytest (see requirements.txt)
- .gitignore covers `.venv/`, `__pycache__/`, `*.db`

## Structure
```
video-vault/
  vault/
    __init__.py
    db.py       # SCHEMA + connect() only
    crud.py     # all data functions (create/read/update/delete)
    fetch.py    # yt-dlp: get_info(url) -> dict
    cli.py      # Click commands
  tests/
  requirements.txt
  README.md
  CLAUDE.md
```

## Key decisions (and why)
- **SQLite** (built-in sqlite3): single-user local tool, no server setup. Plan to move to Firebase later when it becomes a website (Firestore or Data Connect/Postgres); because all DB code is isolated in db.py/crud.py, only those files should need to change.
- **Click** for the CLI instead of argparse (my choice).
- **db.py vs crud.py split:** db.py only sets up the database; crud.py holds every function that reads or changes data.
- **Video primary key = YouTube video ID** (11 chars), so duplicates are impossible even with different URL formats. `INSERT OR IGNORE` skips duplicates.
- Always use `?` placeholders in SQL, never f-strings (SQL injection).
- `conn.row_factory = sqlite3.Row` so rows are accessed like `row["title"]`.
- `duration_sec` stored as an integer; format as h:mm:ss only when displaying.
- Timestamps use `CURRENT_TIMESTAMP` (UTC, stored as TEXT).
- `delete_video` deletes the video's notes first, then the video.

## Schema
- `videos(id TEXT PK, url TEXT NOT NULL, title TEXT, channel TEXT, duration_sec INTEGER, added_at TEXT DEFAULT CURRENT_TIMESTAMP)`
- `notes(id INTEGER PK AUTOINCREMENT, video_id TEXT REFERENCES videos(id), body TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP)`

## crud.py functions
`add_video(conn, info)`, `get_video(conn, video_id)`, `list_videos(conn, limit=20)`, `delete_video(conn, video_id)`, `add_note(conn, video_id, body)`, `get_notes(conn, video_id)`, `update_note(conn, note_id, new_body)`, `delete_note(conn, note_id)`.

Each file has an `if __name__ == "__main__":` quick test using `connect(":memory:")`.

## Progress (7-day plan)
- [x] Day 1: setup (repo, venv, structure, .gitignore, requirements)
- [x] Day 2: database layer (db.py), then split CRUD functions into crud.py
- [ ] Day 3: fetch.py with yt-dlp + Click `add` command. My challenge: handle bad URLs with try/except `DownloadError` (from `yt_dlp.utils`) and print a friendly message. Let me attempt it before helping.
- [ ] Day 4: Click commands: add, note, list, show, edit-note, remove, delete-note
- [ ] Day 5: search (LIKE on titles and note bodies; stretch: SQLite FTS5)
- [ ] Day 6: pytest tests with `connect(":memory:")`; edge cases (bad URL, duplicate video, note for missing video)
- [ ] Day 7: README (what it does, install, example commands, screenshot/GIF, next steps), push, pin on GitHub

## Later
- Week 4: web version (Flask/FastAPI), deployed on Firebase.
- Possible columns: rating, watched, upload_date.
