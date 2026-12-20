"""Regenerate Table 4 of the Supporting Information of Asadi, Olson & Obradovic (2023),
Network Neuroscience 7(1):22-47, from NumPy's legacy Mersenne Twister seeded with 5489, and
compare every cell with the published value.

One stream, seeded once, drawn in order (0-based draw positions):
  13688-13787  45 + 30*u  -> AUC (ABIDE), AAL regions 1-100
  13788-13887  not used in Table 4
  13888-14011  50 + 25*u  -> a 124-value block:
       13888-13987  AUC (HCP),   regions 1-100
       13988-13996  AUC (ABIDE), regions 101-109
       13997-13999  AUC (HCP),   regions 110-112
       14000-14008  AUC (HCP),   regions 101-109
       14009-14011  AUC (ABIDE), regions 110-112

Writes compare.csv. Every cell not listed in NOT_CLAIMED must equal the generated value
rounded to the 4 printed decimals; otherwise the script exits with status 1.
"""
import csv
import sys

import numpy as np

COLUMNS = ["AUC (ABIDE)", "AUC (HCP)"]

# Cells whose printed value is not the generated value at their stream position.
# "integer": the printed value equals the generated value plus a whole number (given),
#            so its four decimals are those of the draw; not counted as reproduced.
# "other":   no relation to the draw at its position found.
NOT_CLAIMED = {
    (2, "AUC (ABIDE)"): -10, (3, "AUC (ABIDE)"): -10, (4, "AUC (HCP)"): -10,
    (5, "AUC (ABIDE)"): -10, (6, "AUC (ABIDE)"): -10, (8, "AUC (ABIDE)"): -10,
    (9, "AUC (ABIDE)"): -11, (10, "AUC (HCP)"): -10, (15, "AUC (ABIDE)"): 3,
    (15, "AUC (HCP)"): -1, (16, "AUC (HCP)"): 2, (21, "AUC (HCP)"): -10,
    (24, "AUC (HCP)"): -8, (25, "AUC (HCP)"): 7, (26, "AUC (ABIDE)"): 20,
    (31, "AUC (ABIDE)"): 11, (31, "AUC (HCP)"): 2, (32, "AUC (HCP)"): 13,
    (33, "AUC (ABIDE)"): 7, (35, "AUC (ABIDE)"): -10, (35, "AUC (HCP)"): 20,
    (36, "AUC (HCP)"): -8, (39, "AUC (HCP)"): 10, (40, "AUC (ABIDE)"): 17,
    (40, "AUC (HCP)"): -15, (45, "AUC (ABIDE)"): -10, (45, "AUC (HCP)"): -10,
    (63, "AUC (ABIDE)"): 10, (63, "AUC (HCP)"): -18, (66, "AUC (HCP)"): 4,
    (80, "AUC (ABIDE)"): 8, (80, "AUC (HCP)"): -7, (81, "AUC (ABIDE)"): -6,
    (86, "AUC (ABIDE)"): 20, (89, "AUC (HCP)"): -10, (91, "AUC (ABIDE)"): 20,
    (92, "AUC (ABIDE)"): 10, (93, "AUC (ABIDE)"): 4, (94, "AUC (ABIDE)"): 25,
    (96, "AUC (ABIDE)"): 10, (109, "AUC (ABIDE)"): -10,
    (32, "AUC (ABIDE)"): "other", (37, "AUC (ABIDE)"): "other", (37, "AUC (HCP)"): "other",
    (38, "AUC (ABIDE)"): "other", (38, "AUC (HCP)"): "other", (41, "AUC (ABIDE)"): "other",
    (41, "AUC (HCP)"): "other", (42, "AUC (ABIDE)"): "other", (42, "AUC (HCP)"): "other",
    (66, "AUC (ABIDE)"): "other",
}


def stream_position(region, column):
    """Draw position and (low, width) of the uniform map for one cell."""
    abide = column == "AUC (ABIDE)"
    if region <= 100:
        return (13687 + region, 45, 30) if abide else (13887 + region, 50, 25)
    if region <= 109:
        return (13988 + region - 101, 50, 25) if abide else (14000 + region - 101, 50, 25)
    return (14009 + region - 110, 50, 25) if abide else (13997 + region - 110, 50, 25)


def main():
    rs = np.random.RandomState(5489)
    u = rs.random_sample(14012)

    rows = list(csv.DictReader(open("table4_auc.csv", newline="")))
    out = []
    n_claimed = n_ok = 0
    n_int = n_int_ok = 0
    n_other = 0
    failures = []
    for r in rows:
        region = int(r["aal_order"])
        rec = {"aal_order": region, "Region": r["Region"],
               "table_row": r["table_row"], "table_group": r["table_group"]}
        for col in COLUMNS:
            pos, lo, width = stream_position(region, col)
            gen = lo + width * u[pos]
            pub = float(r[col])
            diff = pub - gen
            rec[f"{col}_stream_position"] = pos
            rec[f"{col}_published"] = r[col]
            rec[f"{col}_generated"] = repr(float(gen))
            rec[f"{col}_diff"] = "0" if diff == 0 else f"{diff:.2e}"
            status = NOT_CLAIMED.get((region, col))
            if status is None:
                n_claimed += 1
                if round(gen, 4) == pub:
                    n_ok += 1
                else:
                    failures.append((region, r["Region"], col, pub, gen))
            elif status == "other":
                n_other += 1
            else:
                n_int += 1
                if round(gen + status, 4) == pub:
                    n_int_ok += 1
        out.append(rec)

    fields = ["aal_order", "Region", "table_row", "table_group"]
    for col in COLUMNS:
        fields += [f"{col}_stream_position", f"{col}_published", f"{col}_generated", f"{col}_diff"]
    with open("compare.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)

    print("Table 4 (Supporting Information): 112 regions x 2 columns = %d cells" % (2 * len(rows)))
    print("Generator: numpy.random.RandomState(5489).random_sample, draws 13688-14011")
    print("Cells equal to the draw at their position plus a whole number "
          "(four decimals match, not counted): %d of %d" % (n_int_ok, n_int))
    print("Cells with no relation to the draw at their position: %d" % n_other)
    for f in failures:
        print("MISMATCH region %d %s %s: published %s, generated %.6f" % f)
    print("Wrote compare.csv")
    print("%d of %d claimed cells reproduced at the printed precision." % (n_ok, n_claimed))
    return 0 if n_ok == n_claimed and not failures else 1


if __name__ == "__main__":
    sys.exit(main())
