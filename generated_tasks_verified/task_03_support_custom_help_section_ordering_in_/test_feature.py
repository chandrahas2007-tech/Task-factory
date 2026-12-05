import click
from click.formatting import HelpFormatter

def test_help_formatter_custom_ordering():
    formatter = HelpFormatter()
    with formatter.section("Custom Section"):
        formatter.write_text("Hello World")
    assert "Custom Section" in formatter.getvalue()