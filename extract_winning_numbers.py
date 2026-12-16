#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdf"]
# ///
"""Extract the winning numbers of the Spanish Christmas Lottery from the
official prize lists (one PDF per year, named ``<year>.pdf``).

Only the numbers that came out of the big drum are extracted: the 13 major
prizes and the *pedrea*. Numbers that win a prize only because of a major
prize (approximations, same hundred, same last two digits) are skipped,
since they did not come from the drum.

The result is written as a CSV file with the columns ``year``, ``number``
and ``prize`` (euros per *billete*, i.e. 10 *décimos*).

Usage:
    python extract_winning_numbers.py [--input winning_numbers] [--output winning_numbers.csv]
"""

import argparse
import csv
import logging
import re
import sys
from pathlib import Path

from pypdf import PdfReader

# Pedrea lines contain only dots between the number and the prize, e.g.
#   00005 . . . . . 1000
#   14565 . . . . .1000
# Lines with letters between them are prizes derived from a major prize and
# must be skipped:
#   00058. . t . . 1000   (t: same last two digits as one of the top 3 prizes)
#   00100. . c . .1000    (c: same hundred as one of the top 5 prizes)
#   70047 . a . 12500     (a: approximation to one of the top 3 prizes)
PEDREA_RE = re.compile(r"^(\d{5})([\s.]+)(\d+)$")

# Major prizes span two lines: the number, and then the prize with thousands
# separators, e.g.
#   79432
#   4.000.000
MAJOR_NUMBER_RE = re.compile(r"^\d{5}$")
MAJOR_PRIZE_RE = re.compile(r"^\d{1,3}(?:\.\d{3})+$")

PEDREA_PRIZE = 1000  # euros per billete
NUM_MAJOR_PRIZES = 13  # 1st, 2nd, 3rd, 2x 4th and 8x 5th prizes


def expected_numbers(year: int) -> int:
    """Number of balls in the small drum: 1787 until 2010, 1807 since 2011."""
    return 1787 if year <= 2010 else 1807


def extract_numbers(pdf: Path) -> list[tuple[int, int]]:
    """Return ``(number, prize)`` pairs for the numbers drawn from the drum."""
    lines = []
    for page in PdfReader(pdf).pages:
        lines += [line.strip() for line in page.extract_text().splitlines()]

    results = []
    for i, line in enumerate(lines):
        if m := PEDREA_RE.match(line):
            number, _, prize = m.groups()
            if int(prize) != PEDREA_PRIZE:
                raise ValueError(f"{pdf}: unexpected pedrea prize in line {line!r}")
            results.append((int(number), PEDREA_PRIZE))
        elif (
            MAJOR_NUMBER_RE.match(line)
            and i + 1 < len(lines)
            and MAJOR_PRIZE_RE.match(lines[i + 1])
        ):
            results.append((int(line), int(lines[i + 1].replace(".", ""))))
    return results


def validate(year: int, results: list[tuple[int, int]]) -> None:
    numbers = [number for number, _ in results]
    if len(numbers) != len(set(numbers)):
        raise ValueError(f"{year}: some numbers appear more than once")
    n_major = sum(prize > PEDREA_PRIZE for _, prize in results)
    if n_major != NUM_MAJOR_PRIZES:
        raise ValueError(f"{year}: found {n_major} major prizes, expected {NUM_MAJOR_PRIZES}")
    if len(numbers) != expected_numbers(year):
        raise ValueError(
            f"{year}: found {len(numbers)} numbers, expected {expected_numbers(year)}"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("winning_numbers"),
        help="folder with the <year>.pdf files (default: %(default)s)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("winning_numbers.csv"),
        help="CSV file to write (default: %(default)s)",
    )
    args = parser.parse_args()

    # pypdf warns about fonts it cannot fully parse; the digits are unaffected
    logging.getLogger("pypdf").setLevel(logging.ERROR)

    pdfs = sorted(p for p in args.input.glob("*.pdf") if p.stem.isdigit())
    if not pdfs:
        print(f"No <year>.pdf files found in {args.input}", file=sys.stderr)
        return 1

    rows = []
    for pdf in pdfs:
        year = int(pdf.stem)
        results = extract_numbers(pdf)
        validate(year, results)
        rows += [(year, number, prize) for number, prize in sorted(results)]
        print(f"{year}: {len(results)} numbers")

    with args.output.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "number", "prize"])
        writer.writerows((year, f"{number:05d}", prize) for year, number, prize in rows)
    print(f"Wrote {len(rows)} rows to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
