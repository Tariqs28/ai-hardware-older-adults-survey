"""Generate results figures for the ACM paper directly from the survey export.

All values are computed from the raw LimeSurvey CSV under the analysis sample
defined in the paper (confirmed 65+ AND reached the final survey page, n = 41).
No value is hard-coded; nothing is invented.
"""

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

CSV = "../2_Survey/Team2G_Survey_RawData.csv"
OUT = "../1_Paper/LaTeX_Source/figures"

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})

INK = "#1f2933"
MUTED = "#8c9196"
ACCENT = "#2f5d78"

DEVICES = [
    ("AI care companion", "Care\ncompanion"),
    ("AI voice assistant", "Voice\nassistant"),
    ("AI fall-detection band or pendant", "Fall-detection\nband"),
    ("AI medication assistant", "Medication\nassistant"),
    ("AI home activity sensors", "Home activity\nsensors"),
    ("AI cardiac smartwatch", "Cardiac\nsmartwatch"),
]

LIK7 = {"Very unlikely": 1, "Unlikely": 2, "Somewhat unlikely": 3, "Not sure": 4,
        "Somewhat likely": 5, "Likely": 6, "Very likely": 7}
AGR7 = {"Strongly disagree": 1, "Disagree": 2, "Somewhat disagree": 3,
        "Neither agree nor disagree": 4, "Somewhat agree": 5, "Agree": 6,
        "Strongly agree": 7}

P = "Please rate how much you agree with each statement. "

PREDICTORS = [
    ("FC1", "Have the resources and support needed",
     "[I have the resources and support I would need to use an AI device.]"),
    ("EE2", "Easy to use once understood",
     "[I would find an AI device easy to use once I understood how it works.]"),
    ("SI2", "A trusted doctor or nurse would encourage use",
     "[A doctor, nurse or other healthcare professional I trust would encourage me to use AI devices.]"),
    ("SI1", "Important others think I should use one",
     "[People who are important to me (family, friends) think I should use AI devices.]"),
    ("EE1", "Learning to use one would be easy",
     "[Learning to use an AI device would be easy for me.]"),
    ("TR1", "Trust the device to work correctly",
     "[I would trust an AI device to work correctly when I really needed it.]"),
    ("FC2", "Help would be available if needed",
     "[If I had a problem with an AI device, help would be available to me.]"),
    ("PE1", "Would ease managing health or safety",
     "[An AI device would make it easier for me to manage daily health or safety needs.]"),
    ("PE2", "Would help me stay independent",
     "[Using an AI device would help me stay independent.]"),
    ("B_USE", "Physical usability is a barrier",
     "[Physical aspects (small text, small buttons, unclear sounds) would make an AI device difficult for me to use.]"),
    ("AX1", "Feel apprehensive or uneasy",
     "[I feel apprehensive or uneasy about using AI devices.]"),
    ("B_PRIV", "Concerned who can access my data",
     "[I am concerned about who could see or access the information an AI device collects about me.]"),
    ("B_EMO", "Would feel labelled as frail",
     "[Using an AI device would make me feel less independent, or labelled as frail or unwell.]"),
    ("B_COST", "Cost is a barrier",
     "[The cost of buying, installing or maintaining an AI device would be a barrier for me.]"),
]


def analysis_sample():
    df = pd.read_csv(CSV)
    return df[df["Last page"].eq(10)
              & df["Are you 65 years of age or older?"].eq("Yes")].copy()


def fig_device_ratings(d):
    """Stacked distribution plus mean marker for each device condition."""
    col = "How likely would you be to try each of these devices in your own home? [{}]"
    scores = pd.DataFrame({lab: d[col.format(k)].map(LIK7) for k, lab in DEVICES})
    order = list(scores.columns)

    # Collapse the 7-point scale into three readable bands for the stacked bars.
    bands = [("Unlikely (1–3)", lambda s: s.between(1, 3), "#ccd1d5"),
             ("Not sure (4)", lambda s: s.eq(4), "#909aa2"),
             ("Likely (5–7)", lambda s: s.between(5, 7), ACCENT)]

    # Order the panel by mean rating so the ranking is readable at a glance.
    order = sorted(order, key=lambda c: scores[c].mean())

    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    x = np.arange(len(order))
    bottom = np.zeros(len(order))
    for label, test, colour in bands:
        vals = np.array([test(scores[c]).sum() / scores[c].notna().sum() * 100
                         for c in order])
        ax.bar(x, vals, bottom=bottom, width=0.6, color=colour,
               label=label, edgecolor="white", linewidth=0.8)
        for xi, (v, b) in enumerate(zip(vals, bottom)):
            if v >= 9:
                ax.text(xi, b + v / 2, f"{v:.0f}%", ha="center", va="center",
                        fontsize=7.5,
                        color="white" if colour == ACCENT else INK)
        bottom += vals

    # Report the mean beneath each condition rather than on a second axis,
    # which keeps the distribution and the central tendency legible together.
    labels = [f"{c}\n$M$ = {scores[c].mean():.2f}" for c in order]
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Share of respondents")
    ax.set_ylim(0, 100)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_yticklabels(["0", "25%", "50%", "75%", "100%"])
    ax.tick_params(axis="x", length=0)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13),
              ncol=3, frameon=False, handlelength=1.3, columnspacing=1.8)

    fig.tight_layout()
    fig.savefig(f"{OUT}/fig-device-ratings.pdf", bbox_inches="tight")
    plt.close(fig)
    return {lab: scores[lab].mean() for lab in order}


def fig_correlations(d):
    """Spearman correlation of every predictor with adoption intention (BI1)."""
    bi1 = d[P + "[I intend to try or use an AI device in the near future.]"].map(AGR7)
    rows = []
    for code, label, item in PREDICTORS:
        x = d[P + item].map(AGR7)
        m = x.notna() & bi1.notna()
        r, p = spearmanr(x[m], bi1[m])
        rows.append((code, label, r, p))
    rows.sort(key=lambda t: t[2])

    fig, ax = plt.subplots(figsize=(7.0, 4.0))
    y = np.arange(len(rows))
    for yi, (code, label, r, p) in zip(y, rows):
        sig = p < 0.05
        colour = ACCENT if sig else MUTED
        ax.plot([0, r], [yi, yi], color=colour, linewidth=1.1,
                alpha=0.9 if sig else 0.6, zorder=1)
        ax.scatter([r], [yi], s=34, color=colour, zorder=3,
                   edgecolor="white", linewidth=0.6)
        off = 8 if r >= 0 else -8
        ax.annotate(f"{r:.2f}" + ("" if sig else " (ns)"), (r, yi),
                    textcoords="offset points", xytext=(off, 0),
                    ha="left" if r >= 0 else "right", va="center",
                    fontsize=7.5, color=colour)

    ax.axvline(0, color=INK, linewidth=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{c} · {l}" for c, l, _, _ in rows])
    ax.set_xlim(-0.35, 0.95)
    ax.set_xticks([-0.25, 0, 0.25, 0.5, 0.75])
    ax.set_xlabel("Spearman $r$ with adoption intention (BI1), $n=41$")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color="#e6e8ea", linewidth=0.6, zorder=0)
    ax.set_axisbelow(True)

    handles = [plt.Line2D([], [], marker="o", linestyle="none", color=ACCENT,
                          markersize=5.5, label="$p < .05$"),
               plt.Line2D([], [], marker="o", linestyle="none", color=MUTED,
                          markersize=5.5, label="not significant")]
    ax.legend(handles=handles, loc="lower right", frameon=False)

    fig.tight_layout()
    fig.savefig(f"{OUT}/fig-correlations.pdf", bbox_inches="tight")
    plt.close(fig)
    return rows


if __name__ == "__main__":
    d = analysis_sample()
    assert len(d) == 41, f"expected the n=41 analysis sample, got {len(d)}"
    means = fig_device_ratings(d)
    rows = fig_correlations(d)
    print("device means:", {k: round(v, 2) for k, v in means.items()})
    print("correlations:")
    for code, label, r, p in sorted(rows, key=lambda t: -t[2]):
        print(f"  {code:7s} r={r:+.3f} p={p:.4f}  {label}")
