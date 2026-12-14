import click 
from vault.db import connect
from vault.crud import add_video
from vault.fetch import get_info

@click.group()
def cli():
    """A simple video notes database tracker."""







if __name__ == "__main__":
    cli()
