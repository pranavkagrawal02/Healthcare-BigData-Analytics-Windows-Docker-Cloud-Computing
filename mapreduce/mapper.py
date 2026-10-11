#!/usr/bin/env python3
"""Hadoop Streaming mapper: count lab tests by department."""

import csv
import sys

reader = csv.reader(sys.stdin)
for row in reader:
    if not row or row[0] == "lab_id":
        continue
    try:
        department = row[4].strip()
        if department:
            print(f"{department}\t1")
    except IndexError:
        continue
