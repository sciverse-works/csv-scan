# CSV Scan

Check a CSV before importing it. See record and column counts, blank or missing fields per column, and records with an unexpected field count. Requires Python 3.10+ with no third-party packages.

```sh
python csv_scan.py data.csv
python csv_scan.py export.csv --delimiter ";"
```

The first record is the header. Use UTF-8 input, with or without a BOM. Quoted fields can contain separators and line breaks. Empty records are skipped. Exit codes are 0 for consistent field counts, 1 for inconsistent field counts, and 2 for invalid arguments or unreadable input.
