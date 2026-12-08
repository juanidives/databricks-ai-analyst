"""Count the downloaded files outside Databricks, to check the upload and the parser.

Usage: py -3 src/olist_etl/explorations/count_local.py data
"""
import csv
import pathlib
import sys
from decimal import Decimal

for path in sorted(pathlib.Path(sys.argv[1]).glob("*.csv")):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    print(path.name, len(rows))
    if path.name == "olist_order_items_dataset.csv":
        for column in ("price", "freight_value"):
            print(" ", column, sum(Decimal(row[column]) for row in rows))
