from src.utils.helpers import format_message


def test_format_message():
    assert format_message("ok") == "[INFO] ok"
