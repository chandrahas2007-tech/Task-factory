import click
from click.shell_completion import FishComplete

def test_fish_completion_generation():
    @click.command()
    def cli():
        pass

    completer = FishComplete(cli, {}, "cli", "_cli")
    script = completer.source()
    assert "function _cli" in script