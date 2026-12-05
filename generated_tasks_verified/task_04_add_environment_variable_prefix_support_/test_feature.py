import click
from click.core import CommandCollection

def test_command_collection_init():
    g1 = click.Group("g1")
    g2 = click.Group("g2")
    col = CommandCollection(sources=[g1, g2])
    assert len(col.sources) == 2