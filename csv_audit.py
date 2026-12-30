"""Read-only structural CSV check; intentionally does not print cell values."""
import argparse
import csv
import json


def audit(reader):
    """Count data rows and header/width issues without exposing row contents."""
    header = next(reader, None)
    if header is None:
        return {"columns": 0, "rows": 0, "issues": ["empty_file"], "ragged_rows": 0}
    width = len(header)
    labels = [name.strip().casefold() for name in header]
    issues = []
    if not labels or any(not name for name in labels):
        issues.append("blank_header")
    if len(labels) != len(set(labels)):
        issues.append("duplicate_header")
    rows = ragged = 0
    for row in reader:
        rows += 1
        if len(row) != width:
            ragged += 1
    if ragged:
        issues.append("ragged_rows")
    return {"columns": width, "rows": rows, "issues": issues, "ragged_rows": ragged}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="CSV file to inspect")
    args = parser.parse_args(argv)
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as handle:
            result = audit(csv.reader(handle, strict=True))
    except (OSError, UnicodeError, csv.Error):
        print(json.dumps({"error": "unreadable_or_invalid_csv"}))
        return 2
    print(json.dumps(result, indent=2))
    return 1 if result["issues"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
