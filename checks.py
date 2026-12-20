"""Consistency checks on Table 4 of the Supporting Information. Reads table4_auc.csv and the
compare.csv written by replay.py (run replay.py first)."""
import csv
from collections import Counter

import numpy as np

rows = list(csv.DictReader(open("table4_auc.csv", newline="")))
cmp_rows = list(csv.DictReader(open("compare.csv", newline="")))
COLS = ["AUC (ABIDE)", "AUC (HCP)"]

cells = []  # (region number, name, column, published, generated, offset or None)
for r in cmp_rows:
    for col in COLS:
        pub = float(r[f"{col}_published"])
        gen = float(r[f"{col}_generated"])
        d = pub - gen
        if round(gen, 4) == pub:
            kind = "exact"
        elif abs(d - round(d)) < 6e-5:
            kind = "integer"
        else:
            kind = "other"
        cells.append(dict(region=int(r["aal_order"]), name=r["Region"], col=col, pub=pub, gen=gen,
                          kind=kind, k=int(round(d)) if kind == "integer" else None))

print("1. Cells by relation to the draw at their stream position")
for col in COLS:
    for part, sel in (("regions 1-100", lambda c: c["region"] <= 100),
                      ("regions 101-112", lambda c: c["region"] > 100)):
        cs = [c for c in cells if c["col"] == col and sel(c)]
        n = Counter(c["kind"] for c in cs)
        print(f"   {col:12s} {part:16s} exact {n['exact']:3d}  draw + whole number {n['integer']:3d}"
              f"  other {n['other']:2d}  (of {len(cs)})")
n = Counter(c["kind"] for c in cells)
print(f"   all 224 cells: exact {n['exact']}, draw + whole number {n['integer']}, other {n['other']}")

print("\n2. Whole-number offsets (published - generated) of the 'draw + whole number' cells")
ks = Counter(c["k"] for c in cells if c["kind"] == "integer")
print("   " + ", ".join(f"{k:+d}: {v}" for k, v in sorted(ks.items())))
nonexact = sum(1 for c in cells if c["kind"] != "exact")
m10 = [f"{c['region']} {c['name']} ({c['col'][5:-1]})" for c in cells if c["k"] == -10]
print(f"   cells changed by -10: {'; '.join(m10)}")
print(f"   A four-decimal match at a fixed position happens by chance 1 time in 10,000;"
      f" expected among the {nonexact} non-exact cells: {nonexact * 1e-4:.4f}; observed: {n['integer']}")

print("\n3. Ranges")
for col, lo, hi in (("AUC (ABIDE)", 45, 75), ("AUC (HCP)", 50, 75)):
    for kind in ("exact", "integer", "other"):
        v = [c["pub"] for c in cells if c["col"] == col and c["kind"] == kind]
        print(f"   {col:12s} {kind:8s} n={len(v):3d}  published min {min(v):.4f}  max {max(v):.4f}")
    g = [c["gen"] for c in cells if c["col"] == col and c["region"] <= 100]
    print(f"   {col:12s} generated values for regions 1-100: min {min(g):.4f} max {max(g):.4f}"
          f" (map {lo} + {hi - lo} * u)")

print("\n4. Regions the Results text names, with their Table 4 cells")
named = {
    "AUC (ABIDE)": ["Amygdala", "Insula", "Hippocampus", "Frontal Inf", "Cerebellum"],
    "AUC (HCP)": ["Cingulum Post L", "Cingulum Ant R", "Insula L", "Temporal Mid", "Cerebellum",
                  "Hippocampus"],
}
for col in COLS:
    print(f"   {col}: names in the text: {', '.join(named[col])}")
    sel = [c for c in cells if c["col"] == col and any(c["name"].startswith(k) for k in named[col])]
    other = [c for c in cells if c["col"] == col and c not in sel]
    for c in sel:
        tag = f"= draw {c['k']:+d}" if c["kind"] == "integer" else {"exact": "= draw", "other": "no relation"}[c["kind"]]
        print(f"      {c['region']:3d} {c['name']:22s} published {c['pub']:.4f}  draw {c['gen']:.4f}  {tag}")
    for label, group in (("named", sel), ("not named", other)):
        ints = [c["k"] for c in group if c["kind"] == "integer"]
        up = sum(k > 0 for k in ints)
        down = sum(k < 0 for k in ints)
        oth = sum(c["kind"] == "other" for c in group)
        print(f"      {label:9s} regions: {len(group):3d} cells; draw + whole number: {up} raised, {down} lowered;"
              f" other: {oth}; mean published {np.mean([c['pub'] for c in group]):.2f},"
              f" mean of the draws at their positions {np.mean([c['gen'] for c in group]):.2f}")

print("\n5. The 12 regions printed in the last three rows (regions 101-112)")
pos = {}
for r in cmp_rows:
    if int(r["aal_order"]) > 100:
        for col in COLS:
            pos[(int(r["aal_order"]), col)] = int(r[f"{col}_stream_position"])
first = [pos[(k, "AUC (ABIDE)")] for k in range(101, 110)] + [pos[(k, "AUC (HCP)")] for k in range(110, 113)]
second = [pos[(k, "AUC (HCP)")] for k in range(101, 110)] + [pos[(k, "AUC (ABIDE)")] for k in range(110, 113)]
print("   first column of regions 101-112 (ABIDE for 101-109, HCP for 110-112): positions", first)
print("   second column (HCP for 101-109, ABIDE for 110-112): positions", second)
print("   consecutive:", first == list(range(13988, 14000)) and second == list(range(14000, 14012)))

print("\n6. Column means of the printed table")
for col in COLS:
    v = [c["pub"] for c in cells if c["col"] == col]
    g = [c["gen"] for c in cells if c["col"] == col]
    print(f"   {col}: mean of 112 published {np.mean(v):.4f}; mean of the 112 draws at their positions {np.mean(g):.4f}")
