"""Command-line entry point for shiny-new."""

import argparse
from collections.abc import Sequence


def greet(name: str) -> str:
    """Return the greeting for ``name``."""
    return f"Hello, {name}!"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="shiny-new",
        description="Say hello from the terminal.",
    )
    parser.add_argument(
        "-n",
        "--name",
        default="world",
        help="who to greet (default: %(default)s)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(greet(args.name))
    return 0
