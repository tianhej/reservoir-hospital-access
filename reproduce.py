"""Summarise modelled hospital access using only the Python standard library."""
import csv
import gzip
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
with gzip.open(DATA / "journeys.csv.gz", "rt") as stream:
    cells = list(csv.DictReader(stream))

def gap(rows, network):
    weights = [0.0, 0.0]
    totals = [0.0, 0.0]
    for cell in rows:
        if cell["road_min"]:
            group = int(float(cell["road_min"]) > 60)
            weight = float(cell["population"])
            weights[group] += weight
            totals[group] += weight * float(cell[network])
    if min(weights) > 0:
        return totals[1] / weights[1] - totals[0] / weights[0]

groups = defaultdict(list)
for cell in cells:
    groups[cell["reservoir_id"]].append(cell)
print("Reservoir, road gap (min), multimodal gap (min)")
for name, rows in [*sorted(groups.items()), ("Pooled", cells)]:
    print(name, *(round(value, 2) if value is not None else "NA"
                  for value in (gap(rows, "road_min"), gap(rows, "multimodal_min"))))
gained = [cell for cell in cells if cell["multimodal_min"] and float(cell["multimodal_min"]) <= 60
          and (not cell["road_min"] or float(cell["road_min"]) > 60)]
print("Newly within one hour (cells, estimated residents):", len(gained),
      round(sum(float(cell["population"]) for cell in gained)))
