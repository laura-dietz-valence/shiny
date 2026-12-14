import shiny_new


def test_import():
    assert hasattr(shiny_new, "main")
