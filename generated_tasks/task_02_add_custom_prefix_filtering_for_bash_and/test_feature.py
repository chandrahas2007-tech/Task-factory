import click
from click.shell_completion import ShellComplete, CompletionItem

class SubstringComplete(ShellComplete):
    def get_completions(self, ctx, args, incomplete):
        items = [CompletionItem("apple"), CompletionItem("banana"), CompletionItem("pineapple")]
        return [item for item in items if incomplete in item.value]

def test_substring_completion():
    complete = SubstringComplete(click.Command("test"), {}, "test", "_TEST_COMPLETE")
    res = complete.get_completions(None, [], "app")
    assert len(res) == 2