"""
Command line entry point for the simplecalc package.
"""

import argparse
import sys

from .calculator import Calculator


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Evaluate a basic arithmetic expression safely."
    )
    parser.add_argument(
        "expression",
        help='Expression to evaluate, e.g. "2 + 3 * (4 - 1)"',
    )

    args = parser.parse_args()
    calculator = Calculator()

    try:
        result = calculator.calculate(args.expression)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    print(result)


if __name__ == "__main__":
    main()
