# Perception and Barriers of AI Hardware Among Older Adults
## A Mixed-Methods Survey Study — Team 2G submission

Basit Ahemad Ansari · Muhammad Asif · Muhammad Hamza Bilal Baig · Arbab Hafeez · Mohd Tariq Saeed Khan

Faculty 2, Computer Science and Engineering
Frankfurt University of Applied Sciences · Human-Machine Interaction

---

## The paper

**`1_Paper/Team2G_Paper_Perception-and-Barriers-of-AI-Hardware-Among-Older-Adults.pdf`**

ACM `acmart` class, single-column `[manuscript,screen,review]` exactly as the
course template ships it. 11 pages total, **9 pages excluding references**.

> **Note on length.** The brief allows 6–8 pages excluding references. This paper
> is 9. The single-column format cannot hold the device-conditions figure, the
> two data figures and the discussion each figure requires in 8 pages; the body
> was already reduced from roughly 12,400 words to 4,600. Removing one more page
> would mean dropping the conditions figure. If a shorter version is needed, say
> so and the conditions figure moves to the supplementary material.

## Folder map

| Folder | Contents |
|---|---|
| `1_Paper/` | The paper PDF and its complete LaTeX source under `LaTeX_Source/` |
| `2_Survey/` | The questionnaire as fielded, and the raw response export |
| `3_Literature_Review/` | Corrected literature table with Related Work Categorization |
| `4_Qualitative_Evaluation/` | Free-text responses, code frame, code matrix |
| `5_Quantitative_Results/` | Every statistic in the paper, recomputed |
| `6_Taxonomy_Figures/` | The capability taxonomy schemes as image files |
| `7_Analysis_Code/` | Four scripts plus a README on running them |
| `8_Presentation/` | Final presentation, corrected to the n = 41 analysis |
| `9_Original_Materials/` | Everything as it stood before this revision |

## Every file

### 1_Paper
- `Team2G_Paper_...pdf` — the paper
- `LaTeX_Source/main.tex` — main document; compile this one
- `LaTeX_Source/section1_introduction.tex` … `section5_discussion.tex` — the five sections
- `LaTeX_Source/references.bib` — 39 verified references
- `LaTeX_Source/main.bbl` — pre-built bibliography, so it compiles without BibTeX
- `LaTeX_Source/figures/` — the three figures used, plus the three source capability sheets
- `LaTeX_Source/acmart.cls` and the ACM `.bst` / `.bbx` / `.cbx` / `.dbx` files — unmodified from the course template

### 2_Survey
- `Team2G_Survey_Questionnaire.md` — all 22 questions verbatim, response options, both seven-point scales, and the item code (`PE1`, `EE2`, `B_PRIV` …) shown inline against every analysed item so the questionnaire and the results join up; plus the code index and four known instrument faults
- `Team2G_Survey_RawData.csv` — raw LimeSurvey export, 56 rows × 87 columns, byte-identical to the original

### 3_Literature_Review
- `Team2G_Literature_Review_Corrected.xlsx` — five sheets:
  - **Literature Table** — 33 papers with *verified* authors, year, title, venue and DOI written into the cells, the team's own analysis columns carried over, plus verification outcome, what was wrong, Related Work Categorization
  - **Device Anchor Studies** — the six studies grounding the device conditions
  - **Removed Entries** — the nine dropped rows with the evidence for each
  - **Summary** — the counts
  - **Method** — how verification was done and which columns were dropped

### 4_Qualitative_Evaluation
- `Team2G_Qualitative_Coding.xlsx` — Coded Responses · Code Frame · Response × Code Matrix · Method & Caveats

### 5_Quantitative_Results
- `Team2G_Quantitative_Results.xlsx` — Device Ratings · Correlations with BI1 · Statistical Tests · Categorical Items · Demographics · Sample Definition

### 6_Taxonomy_Figures
- `Team2G_Taxonomy_Level1_Notification.png`
- `Team2G_Taxonomy_Level2_Identification.png`
- `Team2G_Taxonomy_Level3_Interaction.png`
- `Team2G_Taxonomy_Grid_All-18-Cells.png` — the composite used as Figure 1

### 7_Analysis_Code
- `README.md` · `verify_statistics.py` · `make_figures.py` · `make_conditions_grid.py` · `build_workbooks.py` · `build_questionnaire.py`

### 8_Presentation
- `Team2G_Final_Presentation.pptx` — chart, test statistics, percentages, limitations and speaker notes all corrected from the superseded n = 42 analysis to n = 41

### 9_Original_Materials
Kept unmodified so every change is checkable: the original literature workbook,
report v3, the ten-scenario catalogue, the Exercise 2 slides, the superseded
n = 42 presentation, and the ACM master template.

## Figures in the paper

1. **Conditions grid** — all eighteen device × capability cells in one figure:
   six devices as rows, three capability levels as columns, with the panel images
   in the cells. Composed from the three capability sheets by
   `make_conditions_grid.py`.
2. **Device ratings** — response distribution and mean likelihood-to-try per condition.
3. **Correlations** — Spearman correlation of every predictor with adoption intention.

## Building the paper

```
cd 1_Paper/LaTeX_Source
pdflatex main
bibtex   main
pdflatex main
pdflatex main
```

On Overleaf, upload `LaTeX_Source/` and set `main.tex` as the main document.
Verified to build from a clean extraction with **zero undefined citations and
zero undefined references**.

`main.tex` carries one guarded line,
`\IfFileExists{libertine.sty}{}{\usepackage{txfonts}}`. acmart typesets in
Libertine; the guard substitutes a scalable font only where Libertine is absent.
On a full TeX Live or Overleaf it does nothing and may be deleted.

## Verifying the numbers

```
cd 7_Analysis_Code
python3 verify_statistics.py
```

Recomputes all 40 reported values from the raw export and prints each beside the
value printed in the paper. All 40 currently pass.

## Analysis sample

**n = 41** — confirmed 65 or older **and** reached the final page of the
instrument. From 56 raw responses: 5 left the age gate unanswered, 2 answered
"No" and were correctly routed past the substantive items, leaving 49 eligible;
8 of those did not reach the final page.

## What changed in the literature table

Every one of the 40 original rows, plus the 6 device-anchor studies, was verified
at **locator level**: an article must actually exist at the stated volume, issue
and page range, with the stated authors.

- 16 rows verified as listed
- 15 rows are real papers whose title, journal, volume, pages, year or authors
  were wrong — **the corrected values now sit in the cells**, not just in a note
- 6 rows have no corresponding publication in any index and were removed
- 3 Pew reports excluded as grey literature
- 3 verified papers added

Two columns were dropped. `Verified?` marked several non-existent papers as
verified and cannot be relied on; `Citations (approx.)` is unsourced and changes
continuously. The `Method` sheet records this.

## Submission-checklist mapping

| Requirement | Where |
|---|---|
| Paper PDF | `1_Paper/` |
| No survey link in the paper | Confirmed; raw export supplied instead |
| Survey in the folder | `2_Survey/` |
| Code in a folder with a README on execution | `7_Analysis_Code/` |
| Excel of related papers with Related Work Categorization | `3_Literature_Review/` |
| Quantitative data (.csv) | `2_Survey/Team2G_Survey_RawData.csv` |
| Qualitative evaluation with codes | `4_Qualitative_Evaluation/` |
| Taxonomy schemes as image files | `6_Taxonomy_Figures/` |
| Every data you have, even if unused | `9_Original_Materials/` |
| All of it as a .zip | this archive |
