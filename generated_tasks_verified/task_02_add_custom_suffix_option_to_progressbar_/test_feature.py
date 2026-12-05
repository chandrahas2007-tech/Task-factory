import click

def test_progressbar_custom_format():
    bar = click.progressbar([1, 2, 3], label="Test", fill_char="=")
    assert bar.label == "Test"
