"""Command line entry point: python -m textstats [file]  (reads stdin if no file)."""

import json
import sys

from .core import analyze


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print("usage: python -m textstats [file]", file=sys.stderr)
        return 2
    if args:
        try:
            with open(args[0], encoding="utf-8") as fh:
                text = fh.read()
        except OSError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
    else:
        text = sys.stdin.read()
    print(json.dumps(analyze(text), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
