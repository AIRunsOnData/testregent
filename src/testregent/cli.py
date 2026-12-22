"""Command line entry point. Commands (scan, plan, write, prove, report) come later."""

from __future__ import annotations

import argparse

from testregent import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="testregent",
        description="The testing suite that proves its own tests.",
    )
    parser.add_argument("--version", action="version", version=f"testregent {__version__}")
    parser.parse_args(argv)
    print(f"testregent {__version__}: early preview, not released yet.")
    print("Follow progress: https://github.com/AIRunsOnData/testregent")
    return 0
