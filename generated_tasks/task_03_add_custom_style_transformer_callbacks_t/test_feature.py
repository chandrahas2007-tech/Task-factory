from click.formatting import HelpFormatter

def test_help_formatter_transform():
    formatter = HelpFormatter(heading_transform=lambda s: f"***{s}***")
    formatter.write_heading("Commands")
    assert "***Commands***" in formatter.getvalue()