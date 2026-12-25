"""Scale recipe quantities without rounding fractional amounts."""

import argparse
import csv
from fractions import Fraction
from pathlib import Path
import sys


def scale(path, multiplier):
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.reader(source, strict=True)
        if next(reader, None) != ["ingredient", "amount", "unit"]:
            raise ValueError("expected ingredient,amount,unit header")
        scaled = []
        for number, row in enumerate(reader, 2):
            try:
                ingredient, amount, unit = row
                quantity = Fraction(amount)
                if not ingredient.strip() or not unit.strip() or quantity <= 0:
                    raise ValueError
            except (ValueError, ZeroDivisionError):
                raise ValueError(f"row {number}: expected ingredient, positive amount and unit") from None
            scaled.append((ingredient, str(quantity * multiplier), unit))
        return scaled


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipe", type=Path)
    parser.add_argument("original", type=int, help="original serving count")
    parser.add_argument("target", type=int, help="desired serving count")
    args = parser.parse_args()
    if min(args.original, args.target) <= 0:
        parser.error("serving counts must be positive")
    try:
        rows = scale(args.recipe, Fraction(args.target, args.original))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["ingredient", "amount", "unit"])
    writer.writerows(rows)


if __name__ == "__main__":
    main()
