import pytest

from shiny_new.cli import greet, main


def test_greet():
    assert greet("Laura") == "Hello, Laura!"


def test_main_default(capsys: pytest.CaptureFixture[str]):
    assert main([]) == 0
    assert capsys.readouterr().out == "Hello, world!\n"


def test_main_with_name(capsys: pytest.CaptureFixture[str]):
    assert main(["--name", "Valence"]) == 0
    assert capsys.readouterr().out == "Hello, Valence!\n"
