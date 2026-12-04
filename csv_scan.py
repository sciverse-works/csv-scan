"""Summarize CSV columns and missing fields."""

import argparse
import csv
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--delimiter", choices=[",", ";", "|", "tab"], default=",")
    args = parser.parse_args()
    delimiter = "\t" if args.delimiter == "tab" else args.delimiter

    try:
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            reader = csv.reader(source, delimiter=delimiter, strict=True)
            header = next(reader, [])
            if not header:
                parser.error("expected a header row")
            missing = [0] * len(header)
            records = mismatched = 0
            for row in reader:
                if not row:
                    continue
                records += 1
                if len(row) != len(header):
                    mismatched += 1
                for column in range(len(header)):
                    if column >= len(row) or not row[column].strip():
                        missing[column] += 1
    except (OSError, UnicodeError, csv.Error) as error:
        parser.error(str(error))

    print(f"Data records: {records}")
    print(f"Columns: {len(header)}")
    print(f"Records with unexpected field count: {mismatched}")
    for number, (name, count) in enumerate(zip(header, missing), start=1):
        print(f"  {number}. {name!r}: {count} blank or missing")
    return 1 if mismatched else 0


if __name__ == "__main__":
    raise SystemExit(main())
