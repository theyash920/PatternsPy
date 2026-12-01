#csv.reader is a lazy iterator over the file, so only one row is in memory at a time. I keep just the aggregate state (a dict of totals), not the rows. I open with newline="" so the csv module handles quoted fields that contain newlines.

import csv
from collections import defaultdict

def process_csv(path):
    totals = defaultdict(float)
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)            # lazy: one row at a time
        for row in reader:
            try:
                totals[row["category"]] += float(row["amount"])
            except (KeyError, ValueError):
                continue                      # skip bad rows
    return dict(totals)