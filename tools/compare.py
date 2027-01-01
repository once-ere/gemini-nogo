"""Compare one locally produced example table with its recorded results.

Run from any language folder, for example:
    python ../../../../tools/compare.py ../../results/python.csv path/to/local.csv
Only the Python standard library is required. Nothing is written.
"""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

# This is the same absolute tolerance used for the independent reference tests.
# Comparing decimal text directly avoids hiding a small change by binary rounding.
LIMIT = Decimal("1e-10")


def table(path):
    """Check all seven fields, including zero-based ordering and finite values."""
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream))
    if not rows:
        raise ValueError(f"{path} is empty")
    for k, row in enumerate(rows):
        if len(row) != 7:
            raise ValueError(f"{path}, line {k+1}: expected 7 columns, found {len(row)}")
        if int(row[1]) != k or row[0] != rows[0][0]:
            raise ValueError(f"{path}, line {k+1}: incorrect example or sample index")
        numbers = [Decimal(v) for v in row[2:]]
        if not all(x.is_finite() for x in numbers):
            raise ValueError(f"{path}, line {k+1}: nonfinite value")
        yield int(row[0]), numbers


def compare_tables(reference, actual):
    """Return example ID, row count and maximum error, or raise on the first mismatch."""
    ref, run = list(table(reference)), list(table(actual))
    if len(ref) != len(run):
        raise ValueError(f"Expected {len(ref)} rows, received {len(run)}")
    worst = Decimal(0)
    for k, ((example, control), (number, values)) in enumerate(zip(ref, run)):
        if example != number:
            raise ValueError(f"Expected example {example}, received {number}")
        for col, (expected, seen) in enumerate(zip(control, values), 3):
            delta = abs(expected - seen)
            if delta > LIMIT:
                raise ValueError(f"k={k}, column {col}: expected {expected}, received {seen}")
            worst = max(worst, delta)
    return ref[0][0], len(ref), worst


def compare(reference, actual):
    """Keep the printable line in the guides separate from the numeric report."""
    number, count, worst = compare_tables(reference, actual)
    return f"PASS E{number:02d} | {count} rows | {count*5} values | max difference {worst}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path, help="unchanged CSV from the example's results folder")
    parser.add_argument("actual", type=Path, help="file produced by this run")
    args = parser.parse_args()
    try:
        print(compare(args.reference, args.actual))
    except (ValueError, OSError, InvalidOperation, csv.Error) as error:
        parser.exit(1, f"FAIL: {error}\n")
