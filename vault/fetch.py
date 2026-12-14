from yt_dlp import YoutubeDL

def get_info(url):
    """Look up a YouTube video and return its details as a dict (no download)."""
    options = {"quiet": True, "skip_download": True}
    with YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=False)

    return {
        "id": info["id"],
        "url": url,
        "title": info.get("title"),
        "channel": info.get("channel"),
        "duration_sec": info.get("duration"),
    }


