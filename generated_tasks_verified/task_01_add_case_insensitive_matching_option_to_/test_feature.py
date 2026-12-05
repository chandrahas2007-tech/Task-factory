import click
from click.testing import CliRunner

def test_choice_case_insensitive():
    @click.command()
    @click.option('--fruit', type=click.Choice(['Apple', 'Banana'], case_sensitive=False))
    def cli(fruit):
        click.echo(f"Fruit: {fruit}")

    runner = CliRunner()
    result = runner.invoke(cli, ['--fruit', 'apple'])
    assert result.exit_code == 0
    assert "Fruit: Apple" in result.output