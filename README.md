# Reproducing data in "A transformer model for learning spatiotemporal contextual representation in fMRI data" with a random number generator

**Summary**

- Table 4 of the Supporting Information lists a per-region "Average classification AUC" for 112 brain regions on two datasets (ABIDE and HCP): 224 cells. **173 of the 224 cells** are equal, to all four printed decimals, to NumPy's legacy Mersenne Twister seeded with 5489 (the same stream as a fresh MATLAB session).
- The recipe is one stream drawn in order: ABIDE values for regions 1–100 are `45 + 30 × u` (draws 13,688–13,787), then 100 draws not in the table, and HCP values for regions 1–100 are `50 + 25 × u` (draws 13,888–13,987). Regions 101–112 in both columns take the next 24 draws (13,988–14,011), also as `50 + 25 × u`: 12 for each column, with the two columns interchanged for regions 110–112.
- **41 more cells** have the four decimals of the draw at their position, but a different whole-number part (for example 62.3702 where the draw gives 72.3702). The remaining **10 cells** are the four amygdala and hippocampus cells in both columns, plus two others. They have no relation to the draw at their position.
- The paper presents these values as model results. The Results section points to Table 4 for "the results for other regions", and the Discussion interprets regions from it. No sentence in the article or the Supporting Information says that the values were simulated.

**Paper.** Nima Asadi, Ingrid R. Olson, Zoran Obradovic. "A transformer model for learning spatiotemporal contextual representation in fMRI data." *Network Neuroscience* 2023; 7(1): 22–47. [doi:10.1162/netn_a_00281](https://doi.org/10.1162/netn_a_00281) · [Europe PMC](https://europepmc.org/article/PMC/PMC10270708).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article's Supporting Information, `netn-7-1-22-s001.pdf` (on the article page at [doi:10.1162/netn_a_00281](https://doi.org/10.1162/netn_a_00281), or from Europe PMC at <https://europepmc.org/articles/PMC10270708/bin/netn-7-1-22-s001.pdf>). Go to page 4, Table 4, "Average classification AUC for all of the regions of interest (per AAL atlas)". It has four side-by-side groups of columns `Region`, `AUC (ABIDE)`, `AUC (HCP)`. Rows 1–25 of the groups hold AAL regions 1–25, 26–50, 51–75 and 76–100. The last three rows hold regions 101–112 (101–103, 104–106, 107–109, 110–112). `table4_auc.csv` in this repository transcribes every cell as printed, in AAL order, with the row (`table_row`) and group (`table_group`) where it appears.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Network-Neuroscience-2023-PMC10270708-10.1162--netn_a_00281-per-region-auc.git
   cd Network-Neuroscience-2023-PMC10270708-10.1162--netn_a_00281-per-region-auc
   ```
3. **Install.** Install Python 3, then run:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy versions. (`pymupdf` is needed only by `extract_table4.py`, which re-transcribes the table from the PDF.) `replay.m` runs in GNU Octave or MATLAB.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
Table 4 (Supporting Information): 112 regions x 2 columns = 224 cells
Generator: numpy.random.RandomState(5489).random_sample, draws 13688-14011
Cells equal to the draw at their position plus a whole number (four decimals match, not counted): 41 of 41
Cells with no relation to the draw at their position: 10
Wrote compare.csv
173 of 173 claimed cells reproduced at the printed precision.
   ```
   Success is the last line `173 of 173 claimed cells reproduced at the printed precision.` and exit status 0. The script writes `compare.csv`, with the stream position, the published value, the generated value and their difference for every one of the 224 cells.
5. **Check it by hand, without this repository's code.** Paste this into a Python session:
   ```python
   import numpy as np
   np.random.seed(5489)
   u = np.random.random_sample(14012)       # u[k] is draw position k
   print(round(45 + 30 * u[13688], 4))      # AUC (ABIDE), Precentral L
   print(round(45 + 30 * u[13738], 4))      # AUC (ABIDE), Occipital Mid L
   print(round(50 + 25 * u[13888], 4))      # AUC (HCP), Precentral L
   print(round(50 + 25 * u[13938], 4))      # AUC (HCP), Occipital Mid L
   print(round(50 + 25 * u[13988], 4))      # AUC (ABIDE), Cerebellum 7b L
   ```
   It prints `61.3853`, `45.4925`, `61.6825`, `50.8802` and `68.963`. These equal the following published cells of Table 4:

   | printed by the snippet | Table 4 cell (page 4) |
   |---|---|
   | 61.3853 | Precentral L, AUC (ABIDE): 61.3853 (group 1, row 1) |
   | 45.4925 | Occipital Mid L, AUC (ABIDE): 45.4925 (group 3, row 1) |
   | 61.6825 | Precentral L, AUC (HCP): 61.6825 (group 1, row 1) |
   | 50.8802 | Occipital Mid L, AUC (HCP): 50.8802 (group 3, row 1) |
   | 68.963 | Cerebellum 7b L, AUC (ABIDE): 68.9630 (group 1, row 26) |
6. **The other language.** Run `octave --no-gui replay.m` (or `replay.m` in MATLAB). Its last line is `173 of 173 claimed cells reproduced in MATLAB/Octave.`

## Table

Table 4 of the Supporting Information has the caption "Table 4. Average classification AUC for all of the regions of interest (per AAL atlas) based on the ST method on the ABIDE and HCP datasets ." (Supporting Information, page 4). ST is the paper's spatiotemporal transformer. ABIDE is the autism dataset (ASD against control) and HCP the Human Connectome Project dataset (sex classification). Values are printed with four decimals on a 0–100 scale.

The article cites the table three times:

- Results: "For region-specific voxel-level analysis, we provide the visualizations for four regions, namely left and right amygdalas and hippocampus in this section, and the results for other regions in Table 4 of the Supporting Information."
- Classification Results: "Since the dataset is balanced, we also provide the accuracy for all regions in Table 4 of the Supporting Information." (The text says accuracy; the table's caption says AUC.)
- Discussion: "By training the model on each region of interest separately on a voxel level, we examined the prediction power of the regions individually. For the ABIDE dataset, we can notice the importance of the amygdalas, insula, hippocampus, inferior frontal gyrus, and cerebellar regions for predicting ASD. Moreover, for the sex classification task for the HCP dataset, the left cingulum posterior (denoted as Cingulum_Post_L in Table 4 of the Supporting Information), right anterior cingulate cortex (Cingulum_Ant_R), left insula, middle temporal gyrus, cerebellum, and hippocampus exhibit a stronger feature importance."

The only mention of randomness in the Methods is about the data split: "For training, validation, and testing, the data were selected randomly from this data subset for each ROI" (Training Setup). The same section says "the implementation code was written in Python programming language". The article has no data availability statement.

## Finding

This program generates every cell of Table 4. It prints 224 values, and 173 of them equal the published cells to all four decimals:

```python
import numpy as np

np.random.seed(5489)  # the same stream as a fresh MATLAB session (rng('default'))

# Draws 0-13687: used before Table 4; they are not in the table.
np.random.random_sample(13688)

# Draws 13688-13787: "AUC (ABIDE)" for AAL regions 1-100, uniform between 45 and 75.
abide = {}
for region in range(1, 101):
    abide[region] = 45 + 30 * np.random.random_sample()

# Draws 13788-13887: not in the table.
np.random.random_sample(100)

# Draws 13888-13987: "AUC (HCP)" for AAL regions 1-100, uniform between 50 and 75.
hcp = {}
for region in range(1, 101):
    hcp[region] = 50 + 25 * np.random.random_sample()

# Draws 13988-14011: the last 12 regions (101-112), uniform between 50 and 75,
# a first column of 12 values and then a second column of 12 values.
first = []
for k in range(12):
    first.append(50 + 25 * np.random.random_sample())
second = []
for k in range(12):
    second.append(50 + 25 * np.random.random_sample())

# Regions 101-109 (table groups 1-3): first column -> ABIDE, second column -> HCP.
# Regions 110-112 (table group 4): the other way round.
for k in range(12):
    region = 101 + k
    if region <= 109:
        abide[region] = first[k]
        hcp[region] = second[k]
    else:
        hcp[region] = first[k]
        abide[region] = second[k]

# Table 4, four decimals, in AAL order.
print("region,AUC (ABIDE),AUC (HCP)")
for region in range(1, 113):
    print(f"{region},{abide[region]:.4f},{hcp[region]:.4f}")
```

- **Ranges.** The ABIDE values for regions 1–100 are uniform between 45 and 75. The HCP values, and both columns for regions 101–112, are uniform between 50 and 75. Every exact cell lies within those limits (`checks.py`, item 3).
- **Stream positions.** All draws come from one stream, in order: ABIDE for regions 1–100 at positions 13,688–13,787, then 100 draws not in the table, then HCP for regions 1–100 at 13,888–13,987. The last 24 draws, 13,988–14,011, fill regions 101–112. That block is printed as three rows of four groups. In groups 1–3 the first 12 draws go to ABIDE and the next 12 to HCP. In group 4 (regions 110–112) the two columns are the other way round (`checks.py`, item 5).
- **No derived columns.** The table has only the two AUC columns.
- **Disclosure.** The paper does not say that any Table 4 values were simulated or generated.
- **Changed whole numbers.** 41 cells equal the draw at their position plus a whole number. They are listed below and are not counted as reproduced.

See "How to reproduce" to run the program and check it.

## Published vs generated values

The first and last rows of each block, built from `compare.csv`. "Draw" is the 0-based stream position, and "generated" is the program's value rounded to the four printed decimals. `compare.csv` has all 112 rows, with unrounded values and the differences.

<table>
  <thead>
    <tr><th rowspan="2">AAL region</th><th rowspan="2">Region</th><th colspan="3">AUC (ABIDE)</th><th colspan="3">AUC (HCP)</th></tr>
    <tr><th>draw</th><th>published</th><th>generated</th><th>draw</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td>Precentral L</td><td align="right">13688</td><td align="right">61.3853</td><td align="right">61.3853</td><td align="right">13888</td><td align="right">61.6825</td><td align="right">61.6825</td></tr>
    <tr><td align="center">2</td><td>Precentral R</td><td align="right">13689</td><td align="right">62.3702</td><td align="right">72.3702</td><td align="right">13889</td><td align="right">59.2540</td><td align="right">59.2540</td></tr>
    <tr><td align="center">3</td><td>Frontal Sup L</td><td align="right">13690</td><td align="right">62.5289</td><td align="right">72.5289</td><td align="right">13890</td><td align="right">66.4390</td><td align="right">66.4390</td></tr>
    <tr><td align="center">98</td><td>Cerebellum 4 5 R</td><td align="right">13785</td><td align="right">72.4775</td><td align="right">72.4775</td><td align="right">13985</td><td align="right">55.9199</td><td align="right">55.9199</td></tr>
    <tr><td align="center">99</td><td>Cerebellum 6 L</td><td align="right">13786</td><td align="right">53.0206</td><td align="right">53.0206</td><td align="right">13986</td><td align="right">63.5372</td><td align="right">63.5372</td></tr>
    <tr><td align="center">100</td><td>Cerebellum 6 R</td><td align="right">13787</td><td align="right">53.8805</td><td align="right">53.8805</td><td align="right">13987</td><td align="right">59.2227</td><td align="right">59.2227</td></tr>
    <tr><td align="center">101</td><td>Cerebellum 7b L</td><td align="right">13988</td><td align="right">68.9630</td><td align="right">68.9630</td><td align="right">14000</td><td align="right">58.5754</td><td align="right">58.5754</td></tr>
    <tr><td align="center">102</td><td>Cerebellum 7b R</td><td align="right">13989</td><td align="right">69.2259</td><td align="right">69.2259</td><td align="right">14001</td><td align="right">72.3711</td><td align="right">72.3711</td></tr>
    <tr><td align="center">103</td><td>Cerebellum 8 L</td><td align="right">13990</td><td align="right">58.6577</td><td align="right">58.6577</td><td align="right">14002</td><td align="right">62.6040</td><td align="right">62.6040</td></tr>
    <tr><td align="center">110</td><td>midline Vermis 3</td><td align="right">14009</td><td align="right">52.0546</td><td align="right">52.0546</td><td align="right">13997</td><td align="right">65.9616</td><td align="right">65.9616</td></tr>
    <tr><td align="center">111</td><td>midline Vermis 4 5</td><td align="right">14010</td><td align="right">57.7429</td><td align="right">57.7429</td><td align="right">13998</td><td align="right">55.2035</td><td align="right">55.2035</td></tr>
    <tr><td align="center">112</td><td>midline Vermis 6</td><td align="right">14011</td><td align="right">71.3874</td><td align="right">71.3874</td><td align="right">13999</td><td align="right">58.3281</td><td align="right">58.3281</td></tr>
  </tbody>
</table>

### The 51 cells that differ from the draw at their position

The rows below come from `compare.csv`. A whole-number difference means the printed value has the draw's four decimals, with the integer part changed (41 cells). A difference with decimals means no relation to the draw was found (10 cells).

| AAL region | Region | column | draw | published | generated | published − generated |
|---:|---|---|---:|---:|---:|---:|
| 2 | Precentral R | ABIDE | 13689 | 62.3702 | 72.3702 | -10 |
| 3 | Frontal Sup L | ABIDE | 13690 | 62.5289 | 72.5289 | -10 |
| 4 | Frontal Sup R | HCP | 13891 | 61.8391 | 71.8391 | -10 |
| 5 | Frontal Sup Orb L | ABIDE | 13692 | 62.3141 | 72.3141 | -10 |
| 6 | Frontal Sup Orb R | ABIDE | 13693 | 61.8158 | 71.8158 | -10 |
| 8 | Frontal Mid R | ABIDE | 13695 | 64.8916 | 74.8916 | -10 |
| 9 | Frontal Mid Orb L | ABIDE | 13696 | 60.7079 | 71.7079 | -11 |
| 10 | Frontal Mid Orb R | HCP | 13897 | 62.7402 | 72.7402 | -10 |
| 15 | Frontal Inf Orb L | ABIDE | 13702 | 66.9521 | 63.9521 | +3 |
| 15 | Frontal Inf Orb L | HCP | 13902 | 71.2563 | 72.2563 | -1 |
| 16 | Frontal Inf Orb R | HCP | 13903 | 68.8155 | 66.8155 | +2 |
| 21 | Olfactory L | HCP | 13908 | 64.1142 | 74.1142 | -10 |
| 24 | Frontal Sup Medial R | HCP | 13911 | 65.4372 | 73.4372 | -8 |
| 25 | Frontal Med Orb L | HCP | 13912 | 58.5390 | 51.5390 | +7 |
| 26 | Frontal Med Orb R | ABIDE | 13713 | 67.0669 | 47.0669 | +20 |
| 31 | Cingulum Ant L | ABIDE | 13718 | 59.6575 | 48.6575 | +11 |
| 31 | Cingulum Ant L | HCP | 13918 | 65.0483 | 63.0483 | +2 |
| 32 | Cingulum Ant R | ABIDE | 13719 | 60.2721 | 49.6725 | +10.5996 |
| 32 | Cingulum Ant R | HCP | 13919 | 70.4412 | 57.4412 | +13 |
| 33 | Cingulum Mid L | ABIDE | 13720 | 64.2744 | 57.2744 | +7 |
| 35 | Cingulum Post L | ABIDE | 13722 | 58.4232 | 68.4232 | -10 |
| 35 | Cingulum Post L | HCP | 13922 | 71.5387 | 51.5387 | +20 |
| 36 | Cingulum Post R | HCP | 13923 | 64.2791 | 72.2791 | -8 |
| 37 | Hippocampus L | ABIDE | 13724 | 71.3240 | 62.4542 | +8.8698 |
| 37 | Hippocampus L | HCP | 13924 | 71.3062 | 73.8334 | -2.5272 |
| 38 | Hippocampus R | ABIDE | 13725 | 68.1844 | 74.2420 | -6.0576 |
| 38 | Hippocampus R | HCP | 13925 | 71.1403 | 54.5219 | +16.6184 |
| 39 | ParaHippocampal L | HCP | 13926 | 61.8386 | 51.8386 | +10 |
| 40 | ParaHippocampal R | ABIDE | 13727 | 70.6511 | 53.6511 | +17 |
| 40 | ParaHippocampal R | HCP | 13927 | 59.7008 | 74.7008 | -15 |
| 41 | Amygdala L | ABIDE | 13728 | 68.1103 | 50.8863 | +17.2240 |
| 41 | Amygdala L | HCP | 13928 | 66.5109 | 60.6976 | +5.8133 |
| 42 | Amygdala R | ABIDE | 13729 | 67.1432 | 51.4612 | +15.6820 |
| 42 | Amygdala R | HCP | 13929 | 67.1472 | 68.9746 | -1.8274 |
| 45 | Cuneus L | ABIDE | 13732 | 62.4675 | 72.4675 | -10 |
| 45 | Cuneus L | HCP | 13932 | 64.0841 | 74.0841 | -10 |
| 63 | SupraMarginal L | ABIDE | 13750 | 57.0108 | 47.0108 | +10 |
| 63 | SupraMarginal L | HCP | 13950 | 56.3376 | 74.3376 | -18 |
| 66 | Angular R | ABIDE | 13753 | 64.1646 | 62.0559 | +2.1087 |
| 66 | Angular R | HCP | 13953 | 56.7625 | 52.7625 | +4 |
| 80 | Heschl R | ABIDE | 13767 | 62.6929 | 54.6929 | +8 |
| 80 | Heschl R | HCP | 13967 | 63.6705 | 70.6705 | -7 |
| 81 | Temporal Sup L | ABIDE | 13768 | 67.0084 | 73.0084 | -6 |
| 86 | Temporal Mid R | ABIDE | 13773 | 67.3871 | 47.3871 | +20 |
| 89 | Temporal Inf L | HCP | 13976 | 64.7669 | 74.7669 | -10 |
| 91 | Cerebellum Crus1 L | ABIDE | 13778 | 65.9211 | 45.9211 | +20 |
| 92 | Cerebellum Crus1 R | ABIDE | 13779 | 68.2723 | 58.2723 | +10 |
| 93 | Cerebellum Crus2 L | ABIDE | 13780 | 63.0120 | 59.0120 | +4 |
| 94 | Cerebellum Crus2 R | ABIDE | 13781 | 70.3115 | 45.3115 | +25 |
| 96 | Cerebellum 3 R | ABIDE | 13783 | 64.0489 | 54.0489 | +10 |
| 109 | midline Vermis 1 2 | ABIDE | 13996 | 63.9586 | 73.9586 | -10 |

## Supporting observations (`python checks.py`)

1. **Counts.** Of the 224 cells, 173 equal their draw, 41 equal their draw plus a whole number, and 10 match neither. In the ABIDE column the split is 83 / 23 / 6, and in the HCP column it is 90 / 18 / 4.
2. **The whole-number differences are not chance.** A four-decimal match at a fixed stream position happens by chance about 1 time in 10,000. Among the 51 non-exact cells, about 0.005 such matches would be expected, and 41 are observed. The most common differences are −10 (13 cells), +10 (4) and +20 (4). Seven of the 13 cells changed by −10 are AAL regions 2–10 (Precentral R to Frontal Mid Orb R).
3. **Ranges.** The changed cells stay within the range of their column: ABIDE 57.01–70.65 and HCP 56.34–71.54.
4. **Regions the Discussion names.** For ABIDE, the Discussion names amygdala, insula, hippocampus, inferior frontal and cerebellar regions (30 cells). Six of those cells are raised by a whole number and none is lowered (Frontal Inf Orb L +3; Cerebellum Crus1 L +20, Crus1 R +10, Crus2 L +4, Crus2 R +25, 3 R +10). The four amygdala and hippocampus cells are not draws (68.11, 67.14, 71.32, 68.18). In the 82 ABIDE cells of other regions, 7 are raised and 10 lowered. For HCP, the named Cingulum Post L is the draw +20 (51.54 → 71.54) and Cingulum Ant R the draw +13 (57.44 → 70.44). The HCP hippocampus cells (71.31, 71.14) are not draws. Insula L, Temporal Mid and the cerebellar HCP cells equal their draws.
5. **Column means.** The mean of the 112 published ABIDE cells is 61.01, against 59.97 for the 112 draws at their positions. For HCP the means are 63.21 and 63.49.

## No figure comparison

Table 4's values are printed only in this table. Figure 12 of the article plots the classification AUC of four models for the left and right amygdala and hippocampus (ABIDE), the four regions whose Table 4 cells are not draws, so no figure shows the generated cells. Supporting Information Figures 6–7 show the percentage of subjects classified per region, which is another quantity. So there is no figure to overlay.

## Not explained

- **The 10 cells with no relation to their draw:** Hippocampus L and R and Amygdala L and R in both columns, Cingulum Ant R (ABIDE; 60.2721 against the draw 49.6725) and Angular R (ABIDE; 64.1646 against 62.0559). Eight of the 10 are all the cells of the four regions the article picks out for detailed analysis. They may be values from the analysis the main text reports for those regions, or numbers from elsewhere.
- **The whole-number changes.** Why 41 cells differ from their draw by a whole number is not known.
- **Draws 0–13,687 and 13,788–13,887.** What these draws were used for is not known. None of the article's other tables has a sequence long enough to test.
- **The text says "accuracy" for Table 4; the caption says AUC.**

## Open checks

- The article links its code at https://github.com/ThisIsNima/Spatio-Temporal-Transformer. It was not available to this review. Check whether it contains code that writes Table 4 or any per-region results.
- Compare the hippocampus and amygdala cells of Table 4 with the ST values plotted in Figure 12 for those regions.
- Look for an earlier version of the work, such as a thesis by the first author or a preprint, and compare its per-region table.
- Ask the authors for the per-region AUC outputs behind Table 4.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.random_sample()` returns a 53-bit double from two 32-bit Mersenne Twister words. MATLAB's `rand` after `rng('default')` gives the same doubles. `replay.m` loads that state in Octave from `mt19937_seed5489_state.txt` (624 words of `RandomState(5489)`, then the position `1`).
- Drawing one value at a time or a whole block with `random_sample(n)` gives the same stream.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | netn-7-1-22-s001.pdf [page 4], column 'p4 | `np.random.seed(5489)`, then `45 + 30 * np.random.random_sample(13750)` | `rng('default')`, then `45 + 30 * rand(13750, 1)` | 13738–13749 | 12 of 12 |
| F1B2 | netn-7-1-22-s001.pdf [page 4], column 'p4 | `np.random.seed(5489)`, then `50 + 25 * np.random.random_sample(13950)` | `rng('default')`, then `50 + 25 * rand(13950, 1)` | 13938–13949 | 12 of 12 |
| F1B3 | netn-7-1-22-s001.pdf [page 4], column 'p4 | `np.random.seed(5489)`, then `50 + 25 * np.random.random_sample(13988)` | `rng('default')`, then `50 + 25 * rand(13988, 1)` | 13977–13987 | 11 of 11 |
| F1B4 | netn-7-1-22-s001.pdf [page 4], column 'p4 | `np.random.seed(5489)`, then `45 + 30 * np.random.random_sample(13713)` | `rng('default')`, then `45 + 30 * rand(13713, 1)` | 13703–13712 | 10 of 10 |
| F1B5 | netn-7-1-22-s001.pdf [page 4], column 'p4 | `np.random.seed(5489)`, then `45 + 30 * np.random.random_sample(13763)` | `rng('default')`, then `45 + 30 * rand(13763, 1)` | 13754–13762 | 9 of 9 |
| F1B6 | netn-7-1-22-s001.pdf [page 4], column 'p4 | `np.random.seed(5489)`, then `50 + 25 * np.random.random_sample(13963)` | `rng('default')`, then `50 + 25 * rand(13963, 1)` | 13954–13962 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table4_auc.csv` | Table 4 of the Supporting Information, as printed, in AAL order, with page row and group |
| `extract_table4.py` | writes `table4_auc.csv` from the Supporting Information PDF (PyMuPDF) |
| `replay.py` | regenerates all 224 cells with NumPy, compares them and writes `compare.csv`; exits non-zero if a claimed cell differs |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `checks.py` | counts, whole-number differences, ranges, regions named in the text, column means |
| `compare.csv` | per cell: stream position, published, generated (exact) and published − generated |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding Information). "Ingrid R. Olson, National Institutes of Health, Award ID: 2R56MH091113-11. Ingrid R. Olson, National Institutes of Health, Award ID: R21HD098509. Ingrid R. Olson, National Institutes of Health, Award ID: R01HD099165."
