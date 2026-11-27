# Perception and Barriers of AI Hardware Among Older Adults

**A mixed-methods survey study (n = 41, adults aged 65+)**

![Statistics reproduce](https://github.com/YOUR-USERNAME/ai-hardware-older-adults-survey/actions/workflows/verify.yml/badge.svg)

Course research project · Human-Machine Interaction · Frankfurt University of Applied Sciences · Summer 2026

Basit Ahemad Ansari · Muhammad Asif · Muhammad Hamza Bilal Baig · Arbab Hafeez · **Mohd Tariq Saeed Khan**

📄 [Read the paper (PDF)](1_Paper/Team2G_Paper_Perception-and-Barriers-of-AI-Hardware-Among-Older-Adults.pdf)

---

## TL;DR

AI devices for older adults (voice assistants, fall-detection bands, home sensors, care robots) are heavily marketed, but adoption stays low. We asked adults aged 65+ about six concrete AI devices and measured which barriers and facilitators actually relate to their intention to adopt one.

**The headline finding:** what older adults *say* concerns them and what *statistically relates* to their intention point in nearly opposite directions.

- **59%** named **cost** as their biggest concern, yet cost showed **no relationship** to adoption intention (Spearman r = −.01).
- The strongest correlates were **having resources and support** (r = .74), **ease of use** (r = .71), and **endorsement by a trusted doctor or nurse** (r = .60).
- Willingness differed significantly across devices (Friedman χ²(5) = 21.94, p < .001). The **medication assistant** ranked highest and **home activity sensors** and the **care companion** lowest.

**Design implication:** support infrastructure and credible endorsement are likely to move adoption more than subsidies or privacy messaging alone.

## Results

<p align="center">
  <img src="docs/images/device-ratings.png" width="720" alt="Likelihood-to-try by device">
  <br><em>Likelihood-to-try per device condition, ordered by mean (n = 41).</em>
</p>

<p align="center">
  <img src="docs/images/correlations.png" width="720" alt="Spearman correlations with adoption intention">
  <br><em>Every predictor's Spearman correlation with adoption intention. Facilitators cluster high, and all four barriers sit near zero.</em>
</p>

## Method at a glance

| | |
|---|---|
| **Design** | Cross-sectional, mixed-methods online survey; device type manipulated within subjects (6 conditions) |
| **Instrument** | 12 UTAUT items (performance/effort expectancy, social influence, facilitating conditions, trust, anxiety, intention) + 4 barrier items (usability, privacy, cost, stigma), all on 7-point scales |
| **Sample** | 56 raw responses → **n = 41** confirmed 65+ who completed the survey |
| **Analysis** | Friedman test + Kendall's W (devices), Spearman correlations (predictors), Mann-Whitney U + rank-biserial r (prior awareness), thematic reading of free text |
| **Ethics** | Anonymous, voluntary, GDPR-compliant consent before any substantive item |

<p align="center">
  <img src="docs/images/conditions-grid.png" width="720" alt="Six device conditions by three capability levels">
  <br><em>The six device conditions across three capability levels (notification, identification, interaction).</em>
</p>

## Reproducibility

Every number in the paper is recomputed from the raw survey export, and nothing is hard-coded. A GitHub Actions workflow re-runs the verification on every push (see the badge above).

```bash
pip install -r requirements.txt
cd 7_Analysis_Code
python3 verify_statistics.py      # recomputes all 40 reported statistics and compares them with the paper
python3 make_figures.py           # regenerates Figures 2 and 3
python3 make_conditions_grid.py   # regenerates Figure 1
python3 build_workbooks.py        # rebuilds the results, qualitative and literature workbooks
python3 build_questionnaire.py    # rebuilds the coded questionnaire
```

Expected last line of `verify_statistics.py`:
`All checks passed. Every statistic in the paper reproduces from the raw export.`

To build the paper itself: `cd 1_Paper/LaTeX_Source && pdflatex main && bibtex main && pdflatex main && pdflatex main` (or upload the folder to Overleaf).

## Repository layout

| Folder | Contents |
|---|---|
| `1_Paper/` | Paper PDF and full LaTeX source (ACM `acmart` template) |
| `2_Survey/` | Questionnaire as fielded (item codes inline) and the anonymous raw export (CSV) |
| `3_Literature_Review/` | Literature table with every reference verified at locator level, plus related-work categories |
| `4_Qualitative_Evaluation/` | Free-text responses, code frame and code matrix |
| `5_Quantitative_Results/` | Every statistic in the paper, in one workbook |
| `6_Taxonomy_Figures/` | Device × capability taxonomy schemes |
| `7_Analysis_Code/` | Python analysis scripts ([details](7_Analysis_Code/README.md)) |
| `8_Presentation/` | Final presentation |
| `9_Original_Materials/` | Original literature workbook (input to `build_workbooks.py`) |
| `docs/` | README images and the original course submission notes |

## My contribution

<!-- Replace with what you actually did, e.g.: -->
<!-- - Designed the UTAUT-based questionnaire and barrier items -->
<!-- - Wrote the analysis pipeline (Friedman, Spearman, Mann-Whitney) and figures -->
<!-- - Co-wrote Methodology and Results -->
_To be completed._

## Limitations

Small, online-only sample (83% use the internet daily), so barriers among less digitally engaged older adults are likely understated. The design is cross-sectional and correlational, so it shows association, not causation. Barrier items were measured generically rather than per device. The conclusions are offered as a well-specified hypothesis for a larger study. See Section 5.3 of the paper.

## Data

The survey was anonymous: LimeSurvey stored no identifying data and submission timestamps are masked. Responses were collected with consent for research use under the GDPR.

## Citation

```
Ansari, B. A., Asif, M., Baig, M. H. B., Hafeez, A., & Khan, M. T. S. (2026).
Perception and Barriers of AI Hardware Among Older Adults: A Mixed-Methods Survey Study.
Course research paper, Human-Machine Interaction, Frankfurt University of Applied Sciences.
```
