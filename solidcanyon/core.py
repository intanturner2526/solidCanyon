"""Measure elevation relief for a canyon profile."""

import argparse
import math
from collections.abc import Iterable, Sequence


def relief(elevations: Iterable[float]) -> float:
    """Return the elevation range; reject empty or non-finite profiles."""
    values = list(elevations)
    if not values:
        raise ValueError("provide at least one elevation")
    if not all(math.isfinite(value) for value in values):
        raise ValueError("elevations must be finite")
    result = max(values) - min(values)
    if not math.isfinite(result):
        raise ValueError("elevation range is too large")
    return result


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("elevations", nargs="+", type=float)
    args = parser.parse_args(argv)
    try:
        result = relief(args.elevations)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Relief: {result:g}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
