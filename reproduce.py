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

print("Mean gap in minutes (road only, ferries available):",
      round(gap(cells, "road_min"), 2), round(gap(cells, "multimodal_min"), 2))

def population(rows):
    return sum(float(c["population"]) for c in rows)

def savings(rows):
    return sum(float(c["population"]) * (float(c["road_min"]) - float(c["multimodal_min"])) for c in rows)

def within(c):
    return bool(c["multimodal_min"]) and float(c["multimodal_min"]) <= 60

paired = [c for c in cells if c["road_min"] and c["multimodal_min"]]
far = [c for c in paired if float(c["road_min"]) > 60]
faster = {i: c for i, c in enumerate(cells, 1) if c["road_min"] and c["multimodal_min"]
          and float(c["road_min"]) > float(c["multimodal_min"])}
benefit = list(faster.values())
inside = [c for c in far if within(c)]
outside = [c for c in benefit if not within(c)]
unknown = [c for c in cells if not c["road_min"] and within(c)]
print("Population, paired, road >60 min:", *(round(population(g)) for g in (cells, paired, far)))
print("Newly within 1 h (paired):", len(inside), round(population(inside)))
print("Within 1 h with unknown road time:", len(unknown), round(population(unknown)))
print("Expanded count:", len(inside+unknown), round(population(inside+unknown)))
assert all(float(c["road_min"]) > 60 for c in benefit)
print("Beneficiaries, mean minutes saved:", round(population(benefit)), round(savings(benefit)/population(benefit), 1))
print("Still over 1 h (% beneficiaries, % person-minutes):",
      round(100*population(outside)/population(benefit), 1), round(100*savings(outside)/savings(benefit), 1))

units = defaultdict(list)
seen = set()
with (DATA / "beneficiary_cells.csv").open() as stream:
    for row in csv.DictReader(stream):
        i = int(row["journey_row"])
        assert i not in seen
        seen.add(i)
        if row["study_unit_id"]:
            units[row["study_unit_id"]].append(faster[i])
assert seen == set(faster)
unchanged = [g for g in units.values() if not any(map(within, g))]
subset = [c for g in unchanged for c in g]
print("Communities with savings, of which no coverage gain:", len(units), len(unchanged))
print("No gain communities (cells, residents, % of all person-minutes):",
      len(subset), round(population(subset)), round(100*savings(subset)/savings(benefit), 1))
