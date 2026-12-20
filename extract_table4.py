"""Transcribe Table 4 of the Supporting Information (netn-7-1-22-s001.pdf, page 4) to table4_auc.csv.

Reads sources/netn-7-1-22-s001.pdf (PyMuPDF). The table prints 112 regions in four groups of
(Region, AUC (ABIDE), AUC (HCP)): 25 rows per group for regions 1-100 of the AAL atlas, then
3 rows per group for regions 101-112. Rows are written in AAL order; table_row and
table_group give each region's place on the page. Values are kept exactly as printed.
"""
import csv
import fitz  # PyMuPDF

page = fitz.open("sources/netn-7-1-22-s001.pdf")[3]
words = page.get_text("words")
GROUPS = [(76, 140, 169), (194, 254, 283), (308, 370, 399), (425, 488, 517)]  # x of Region, ABIDE, HCP

lines = {}
for w in words:
    if 105 < w[1] < 445:
        lines.setdefault(round(w[3]), []).append(w)
merged = []
for y in sorted(lines):
    if merged and y - merged[-1][0] < 3:
        merged[-1][1].extend(lines[y])
    else:
        merged.append([y, list(lines[y])])

grid = []
for _, ws in merged:
    row = []
    for gx, ax, hx in GROUPS:
        name = " ".join(w[4] for w in sorted(ws, key=lambda w: w[0]) if gx - 2 <= w[0] < ax - 2)
        a = [w[4] for w in ws if abs(w[0] - ax) < 3][0]
        h = [w[4] for w in ws if abs(w[0] - hx) < 3][0]
        row.append((name, a, h))
    grid.append(row)
assert len(grid) == 28

order = [(r, g) for g in range(4) for r in range(25)] + [(r, g) for g in range(4) for r in range(25, 28)]
with open("table4_auc.csv", "w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["aal_order", "table_row", "table_group", "Region", "AUC (ABIDE)", "AUC (HCP)"])
    for k, (r, g) in enumerate(order, start=1):
        out.writerow([k, r + 1, g + 1, *grid[r][g]])
print("wrote table4_auc.csv:", len(order), "regions")
