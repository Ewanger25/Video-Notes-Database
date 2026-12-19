import click 
from vault.db import connect
from vault.crud import add_video
from vault.fetch import get_info
from yt_dlp.utils import DownloadError

@click.group()
def cli():
    """A simple video notes database tracker."""

@cli.command()
@click.argument("url")
def add(url): 
    """Save a YouTube video."""
    try:
        info = get_info(url)
    except DownloadError:
        click.echo("Couldn't find that video. Check the URL and try again.")
        return
    conn = connect()
    add_video(conn, info)
    click.echo(f"Saved: {info['title']}")





if __name__ == "__main__":
    cli()
