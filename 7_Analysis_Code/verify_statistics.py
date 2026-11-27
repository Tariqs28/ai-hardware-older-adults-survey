"""Recompute every statistic reported in the paper, from the raw survey export.

Run this to verify the paper's numbers independently. It prints each statistic
next to the value printed in the paper and asserts they agree, so any drift in
the data or the sample definition fails loudly rather than silently.

    python3 verify_statistics.py

Requires pandas and scipy.
"""

import sys

import pandas as pd
from scipy.stats import friedmanchisquare, mannwhitneyu, spearmanr

CSV = "../2_Survey/Team2G_Survey_RawData.csv"

LIK7 = {"Very unlikely": 1, "Unlikely": 2, "Somewhat unlikely": 3,
        "Not sure": 4, "Somewhat likely": 5, "Likely": 6, "Very likely": 7}
AGR7 = {"Strongly disagree": 1, "Disagree": 2, "Somewhat disagree": 3,
        "Neither agree nor disagree": 4, "Somewhat agree": 5, "Agree": 6,
        "Strongly agree": 7}
P = "Please rate how much you agree with each statement. "
DEVCOL = "How likely would you be to try each of these devices in your own home? [{}]"

DEVICES = ["AI care companion", "AI voice assistant",
           "AI fall-detection band or pendant", "AI medication assistant",
           "AI home activity sensors", "AI cardiac smartwatch"]

ITEMS = {
    "PE1": "[An AI device would make it easier for me to manage daily health or safety needs.]",
    "PE2": "[Using an AI device would help me stay independent.]",
    "EE1": "[Learning to use an AI device would be easy for me.]",
    "EE2": "[I would find an AI device easy to use once I understood how it works.]",
    "SI1": "[People who are important to me (family, friends) think I should use AI devices.]",
    "SI2": "[A doctor, nurse or other healthcare professional I trust would encourage me to use AI devices.]",
    "FC1": "[I have the resources and support I would need to use an AI device.]",
    "FC2": "[If I had a problem with an AI device, help would be available to me.]",
    "TR1": "[I would trust an AI device to work correctly when I really needed it.]",
    "AX1": "[I feel apprehensive or uneasy about using AI devices.]",
    "BI2": "[I would recommend an AI device to another older adult.]",
    "B_USE": "[Physical aspects (small text, small buttons, unclear sounds) would make an AI device difficult for me to use.]",
    "B_PRIV": "[I am concerned about who could see or access the information an AI device collects about me.]",
    "B_COST": "[The cost of buying, installing or maintaining an AI device would be a barrier for me.]",
    "B_EMO": "[Using an AI device would make me feel less independent, or labelled as frail or unwell.]",
}

# Value as printed in the paper, for each check.
PAPER = {
    "n": 41,
    "friedman_chi2": 21.94, "friedman_p_lt": 0.001, "kendall_w": 0.11,
    "means": {"AI care companion": 3.98, "AI voice assistant": 4.56,
              "AI fall-detection band or pendant": 4.80,
              "AI medication assistant": 5.37,
              "AI home activity sensors": 3.98,
              "AI cardiac smartwatch": 4.34},
    "r": {"FC1": .74, "EE2": .71, "SI2": .60, "SI1": .59, "EE1": .58,
          "TR1": .57, "FC2": .57, "PE1": .53, "PE2": .46, "AX1": .07,
          "B_PRIV": .07, "B_COST": -.01, "B_EMO": -.02, "B_USE": -.12,
          "BI2": .77},
    "mw_u": 309.5, "mw_p": 0.002, "rank_biserial": .59,
    "aware_n": 26, "aware_m": 5.19, "new_n": 15, "new_m": 3.27,
    "b_priv_mean": 5.12,
    "sensitivity_n42_chi2": 23.11, "interim_n26_chi2": 10.87,
}

failures = []


def check(label, computed, expected, tol=0.005):
    ok = abs(computed - expected) <= tol
    print(f"  {'OK ' if ok else 'FAIL'} {label:52s} paper={expected:<8} computed={round(computed, 4)}")
    if not ok:
        failures.append(label)


def main():
    df = pd.read_csv(CSV)
    d = df[df["Last page"].eq(10)
           & df["Are you 65 years of age or older?"].eq("Yes")].copy()

    print("\n== Analysis sample ==")
    print(f"  raw responses                     {len(df)}")
    print(f"  age gate unanswered               {df['Are you 65 years of age or older?'].isna().sum()}")
    print(f"  answered 'No'                     {df['Are you 65 years of age or older?'].eq('No').sum()}")
    print(f"  confirmed eligible                {df['Are you 65 years of age or older?'].eq('Yes').sum()}")
    check("analysis sample n", len(d), PAPER["n"], tol=0)

    print("\n== Device means (Table / Figure 2) ==")
    scores = {dv: d[DEVCOL.format(dv)].map(LIK7).astype(float) for dv in DEVICES}
    for dv in DEVICES:
        check(f"mean {dv}", scores[dv].mean(), PAPER["means"][dv])

    print("\n== Friedman test ==")
    st = friedmanchisquare(*[scores[dv] for dv in DEVICES])
    check("Friedman chi2(5)", st.statistic, PAPER["friedman_chi2"])
    print(f"  {'OK ' if st.pvalue < PAPER['friedman_p_lt'] else 'FAIL'} Friedman p < .001"
          f"{'':36s}computed={st.pvalue:.6f}")
    if st.pvalue >= PAPER["friedman_p_lt"]:
        failures.append("Friedman p")
    check("Kendall W", st.statistic / (len(d) * 5), PAPER["kendall_w"])

    print("\n== Spearman correlations with BI1 (Figure 3) ==")
    bi1 = d[P + "[I intend to try or use an AI device in the near future.]"].map(AGR7).astype(float)
    for code, expected in PAPER["r"].items():
        x = d[P + ITEMS[code]].map(AGR7).astype(float)
        m = x.notna() & bi1.notna()
        r, _ = spearmanr(x[m], bi1[m])
        check(f"r({code}, BI1)", r, expected)

    print("\n== Mann-Whitney, intention by prior AI awareness ==")
    aw = d['Before today, had you heard of "AI" or "smart" devices?']
    g1 = bi1[aw.str.startswith("Yes", na=False)]
    g2 = bi1[aw.str.startswith("No", na=False)]
    u, p = mannwhitneyu(g1, g2, alternative="two-sided")
    check("aware group n", len(g1), PAPER["aware_n"], tol=0)
    check("aware group mean", g1.mean(), PAPER["aware_m"])
    check("new group n", len(g2), PAPER["new_n"], tol=0)
    check("new group mean", g2.mean(), PAPER["new_m"])
    check("Mann-Whitney U", u, PAPER["mw_u"], tol=0.05)
    check("Mann-Whitney p", p, PAPER["mw_p"], tol=0.0005)
    check("rank-biserial", abs(1 - 2 * u / (len(g1) * len(g2))), PAPER["rank_biserial"])

    print("\n== Item means quoted in the text ==")
    bp = d[P + ITEMS["B_PRIV"]].map(AGR7).astype(float)
    check("B_PRIV mean", bp.mean(), PAPER["b_priv_mean"])

    print("\n== Self-report counts ==")
    bar = d["Overall, which single type of barrier concerns you the most?"].value_counts()
    src = d["Who would you trust most to recommend an AI device for you?"].value_counts()
    for label, got, exp in [
        ("cost/access/maintenance", int(bar.get("Cost / access / maintenance", 0)), 24),
        ("none of these concern me", int(bar.get("None of these concern me", 0)), 16),
        ("nurse or health professional", int(src.get("Nurse or other healthcare professional", 0)), 20),
        ("peer older adult", int(src.get("Another older adult who already uses it", 0)), 13),
    ]:
        check(label, got, exp, tol=0)

    print("\n== Functional limitations ==")
    lim = [c for c in d.columns
           if c.startswith("Do any of the following") and "None of these" not in c]
    check("respondents with >=1 limitation", int(d[lim].eq("Yes").any(axis=1).sum()), 37, tol=0)

    print("\n== Sensitivity analyses ==")
    d42 = df[df[[DEVCOL.format(x) for x in DEVICES]].notna().all(axis=1)]
    s42 = friedmanchisquare(*[d42[DEVCOL.format(dv)].map(LIK7).astype(float)
                              for dv in DEVICES])
    check("n=42 rule: sample size", len(d42), 42, tol=0)
    check("n=42 rule: Friedman chi2", s42.statistic, PAPER["sensitivity_n42_chi2"])
    d26 = d.head(26)
    s26 = friedmanchisquare(*[d26[DEVCOL.format(dv)].map(LIK7).astype(float)
                              for dv in DEVICES])
    check("interim n=26: Friedman chi2", s26.statistic, PAPER["interim_n26_chi2"])

    print()
    if failures:
        print(f"FAILED: {len(failures)} check(s) did not match the paper:")
        for f in failures:
            print(f"  - {f}")
        sys.exit(1)
    print("All checks passed. Every statistic in the paper reproduces from the raw export.")


if __name__ == "__main__":
    main()
