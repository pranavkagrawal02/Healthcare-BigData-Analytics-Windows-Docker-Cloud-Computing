#!/usr/bin/env python3
"""Hadoop Streaming reducer: sum test counts by department."""

import sys

current_key = None
current_total = 0

for line in sys.stdin:
    line = line.rstrip("\n")
    if not line:
        continue
    key, value = line.split("\t", 1)
    try:
        value = int(value)
    except ValueError:
        continue

    if current_key is not None and key != current_key:
        print(f"{current_key}\t{current_total}")
        current_total = 0

    current_key = key
    current_total += value

if current_key is not None:
    print(f"{current_key}\t{current_total}")
