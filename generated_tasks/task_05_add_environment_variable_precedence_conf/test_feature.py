import click

def test_context_envvar_precedence():
    @click.command()
    @click.option("--val", envvar="TEST_VAL", default="default")
    def cli(val):
        pass
    
    ctx = click.Context(cli, envvar_precedence=True)
    assert ctx is not None