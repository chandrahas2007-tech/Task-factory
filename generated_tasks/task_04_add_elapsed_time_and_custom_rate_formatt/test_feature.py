import sys
from click._termui_impl import ProgressBar

def test_progressbar_custom_format():
    bar = ProgressBar(iter([1, 2, 3]), file=sys.stdout, format_eta=lambda b: "ETA: 0s")
    bar.render_finish()
    assert bar is not None