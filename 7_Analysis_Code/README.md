# Analysis code

Everything computed in this submission — the three figures, the three
spreadsheets, the questionnaire document, and every statistic in the paper — is
produced by the five scripts in this folder from one input: `../2_Survey/Team2G_Survey_RawData.csv`.

No value is hard-coded from an earlier analysis. If the data or the sample
definition changes, these scripts change with it or fail loudly.

## Requirements

Python 3.10 or later.

```
pip install pandas scipy matplotlib openpyxl pillow
```

## Running

**Run every script from inside this folder.** All paths are relative to it.

```
cd 7_Analysis_Code
```

### 1. `verify_statistics.py` — check every number in the paper

```
python3 verify_statistics.py
```

Recomputes all 40 reported values and prints each beside the value printed in
the paper. Exits `0` if all match, `1` listing the mismatches if any drift.

Expected last line:
`All checks passed. Every statistic in the paper reproduces from the raw export.`

Covers: the analysis sample size, all six device means, the Friedman statistic
and Kendall's *W*, all 15 Spearman correlations, the Mann-Whitney test with its
group statistics and effect size, the privacy item mean, four self-report counts,
the functional-limitation count, and both sensitivity analyses.

### 2. `make_figures.py` — Figures 2 and 3

```
python3 make_figures.py
```

Writes `fig-device-ratings.pdf` and `fig-correlations.pdf` into
`../1_Paper/LaTeX_Source/figures/`. Asserts the analysis sample is exactly
n = 41 and aborts otherwise.

### 3. `make_conditions_grid.py` — Figure 1

```
python3 make_conditions_grid.py
```

Slices the eighteen device-by-capability panels out of the three capability
sheets in `../1_Paper/LaTeX_Source/figures/` and re-lays them as a 6 × 3 grid,
writing `fig-conditions-grid.png` to the same folder. This is what lets all
eighteen cells occupy one figure instead of three. Full-size originals are also
kept in `../6_Taxonomy_Figures/`.

### 4. `build_workbooks.py` — the three spreadsheets

```
python3 build_workbooks.py
```

Writes:

- `../3_Literature_Review/Team2G_Literature_Review_Corrected.xlsx`
- `../4_Qualitative_Evaluation/Team2G_Qualitative_Coding.xlsx`
- `../5_Quantitative_Results/Team2G_Quantitative_Results.xlsx`

The literature workbook takes its verified author, year, title, venue and DOI
fields from `../1_Paper/LaTeX_Source/references.bib`, the same file the paper
compiles against, so the spreadsheet and the paper cannot drift apart. It reads
the team's own analysis columns from the unmodified original workbook in
`../9_Original_Materials/`.

### 5. `build_questionnaire.py` — the questionnaire document

```
python3 build_questionnaire.py
```

Writes `../2_Survey/Team2G_Survey_Questionnaire.md` from the raw export, tagging
every analysed Likert item with the code the paper reports it under (`PE1`,
`EE2`, `B_PRIV` and so on) and every device item with its condition code. This
keeps the questionnaire, the paper, the workbooks and the scripts referring to
each item the same way.

## Analysis sample

Every script uses the same definition:

```python
d = df[df["Last page"].eq(10) & df["Are you 65 years of age or older?"].eq("Yes")]
```

Confirmed 65 or older **and** reached the final page of the instrument:
n = 41 from 56 raw responses.

## Coding of ordinal responses

```python
LIK7 = {"Very unlikely": 1, "Unlikely": 2, "Somewhat unlikely": 3, "Not sure": 4,
        "Somewhat likely": 5, "Likely": 6, "Very likely": 7}
AGR7 = {"Strongly disagree": 1, "Disagree": 2, "Somewhat disagree": 3,
        "Neither agree nor disagree": 4, "Somewhat agree": 5, "Agree": 6,
        "Strongly agree": 7}
```

## Statistical tests

| Question | Test | Effect size |
|---|---|---|
| Do the six devices differ in likelihood-to-try? | Friedman (ordinal, within-subject) | Kendall's *W* |
| Which predictors relate to adoption intention? | Spearman rank correlation | — |
| Does prior AI awareness relate to intention? | Mann-Whitney *U* | rank-biserial *r* |

No multiplicity correction is applied. The correlation matrix is reported in full
and read as a ranking of association strengths; the null results fail
significance by so wide a margin that no plausible correction would change the
conclusion drawn from them.

## Rebuilding everything from scratch

```
cd 7_Analysis_Code
python3 make_conditions_grid.py
python3 make_figures.py
python3 build_workbooks.py
python3 build_questionnaire.py
python3 verify_statistics.py
cd ../1_Paper/LaTeX_Source && pdflatex main && bibtex main && pdflatex main && pdflatex main
```
