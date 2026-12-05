import click
from click.types import ParamType

class CustomType(ParamType):
    name = "custom"
    def __init__(self, sep=","):
        self.sep = sep
    def convert(self, value, param, ctx):
        if isinstance(value, str):
            return [int(x) for x in value.split(self.sep)]
        return value

def test_custom_separator():
    t = CustomType(sep=";")
    assert t.convert("1;2;3", None, None) == [1, 2, 3]