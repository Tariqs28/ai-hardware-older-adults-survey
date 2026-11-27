"""Generate the survey questionnaire document from the raw LimeSurvey export.

The export column headers are the authoritative record of what was asked, so the
questionnaire is reconstructed from them rather than retyped. Every Likert item
is tagged with the code the paper reports it under (PE1, EE2, B_PRIV and so on),
so a reader can move between the questionnaire, the results and the analysis
scripts without a lookup table.

Run from 7_Analysis_Code:  python3 build_questionnaire.py
"""

import io

import pandas as pd
from pandas.api.types import is_numeric_dtype

CSV = "../2_Survey/Team2G_Survey_RawData.csv"
OUT = "../2_Survey/Team2G_Survey_Questionnaire.md"

SKIP = ("Response ID", "Date submitted", "Last page", "Start language", "Seed")

# Item wording -> (code, construct, how the paper uses it)
ITEM_CODES = {
    "An AI device would make it easier for me to manage daily health or safety needs.":
        ("PE1", "Performance expectancy", "predictor"),
    "Using an AI device would help me stay independent.":
        ("PE2", "Performance expectancy", "predictor"),
    "Learning to use an AI device would be easy for me.":
        ("EE1", "Effort expectancy", "predictor"),
    "I would find an AI device easy to use once I understood how it works.":
        ("EE2", "Effort expectancy", "predictor"),
    "People who are important to me (family, friends) think I should use AI devices.":
        ("SI1", "Social influence", "predictor"),
    "A doctor, nurse or other healthcare professional I trust would encourage me to use AI devices.":
        ("SI2", "Social influence", "predictor"),
    "I have the resources and support I would need to use an AI device.":
        ("FC1", "Facilitating conditions", "predictor"),
    "If I had a problem with an AI device, help would be available to me.":
        ("FC2", "Facilitating conditions", "predictor"),
    "I would trust an AI device to work correctly when I really needed it.":
        ("TR1", "Trust", "predictor"),
    "I feel apprehensive or uneasy about using AI devices.":
        ("AX1", "Anxiety", "predictor"),
    "I intend to try or use an AI device in the near future.":
        ("BI1", "Behavioural intention", "DEPENDENT VARIABLE"),
    "I would recommend an AI device to another older adult.":
        ("BI2", "Behavioural intention", "reported but excluded from Figure 3"),
    "Physical aspects (small text, small buttons, unclear sounds) would make an AI device difficult for me to use.":
        ("B_USE", "Usability barrier", "predictor"),
    "I am concerned about who could see or access the information an AI device collects about me.":
        ("B_PRIV", "Privacy barrier", "predictor"),
    "The cost of buying, installing or maintaining an AI device would be a barrier for me.":
        ("B_COST", "Cost barrier", "predictor"),
    "Using an AI device would make me feel less independent, or labelled as frail or unwell.":
        ("B_EMO", "Emotional barrier", "predictor"),
}

DEVICE_CODES = {
    "AI care companion": "DEV_COMPANION",
    "AI voice assistant": "DEV_VOICE",
    "AI fall-detection band or pendant": "DEV_FALL",
    "AI medication assistant": "DEV_MED",
    "AI home activity sensors": "DEV_SENSORS",
    "AI cardiac smartwatch": "DEV_WATCH",
}

EXCLUDED = {"When learning a new device on my own, I feel confident."}

HEADER = """# Survey Instrument, as fielded

**Study:** Perception and Barriers of AI Hardware Among Older Adults
**Platform:** LimeSurvey · **Mode:** online, anonymous
**Eligibility:** adults aged 65 and older, enforced by a self-report age gate
**Raw export:** `Team2G_Survey_RawData.csv` (56 responses, 87 columns)

Reconstructed from the raw export, which is the authoritative record of what was
asked. Question text is reproduced verbatim from the export column headers.

**Item codes.** Every analysed Likert item carries the code the paper reports it
under, shown as `` `CODE` `` before the item text. These are the same codes used
in `../7_Analysis_Code/verify_statistics.py` and in the results workbook, so the
questionnaire, the paper, the spreadsheets and the code all refer to an item the
same way.

**Caveat on response options.** The options listed are those *observed in the 56
raw responses*. An option that was offered but never selected cannot appear here,
so these lists are a lower bound on what respondents were shown, not a guaranteed
complete set. Multi-select questions appear in the export as one Yes/No column
per option; those options are listed together under a single heading.

---

"""

FOOTER = """---

## Scale conventions

- **Agreement items** (`Please rate how much you agree...`): seven points —
  Strongly disagree · Disagree · Somewhat disagree · Neither agree nor disagree ·
  Somewhat agree · Agree · Strongly agree. Coded 1–7 in that order.
- **Likelihood items** (`How likely would you be...`): seven points —
  Very unlikely · Unlikely · Somewhat unlikely · Not sure · Somewhat likely ·
  Likely · Very likely. Coded 1–7 in that order.

## Item code index

| Code | Construct | Role in the analysis | Item |
|---|---|---|---|
"""

FAULTS = """
## Known instrument faults

1. **Confidence item.** `When learning a new device on my own, I feel confident.`
   mixed non-comparable labels (Not at all / Slightly / Somewhat unconfident /
   Moderately / Fairly / Very / Extremely confident). These do not form an
   unambiguous ordinal scale, so the item carries no code and was excluded from
   analysis.
2. **Barrier items are generic.** B\\_USE, B\\_PRIV, B\\_COST and B\\_EMO ask about
   "an AI device" in general, while likelihood-to-try is recorded per device, so
   barrier salience cannot be attributed to an individual device condition.
3. **No per-device barrier or feature item** was fielded and no imagery was
   shown; likelihood-to-try is the only per-device measure collected.
4. **No item on perceived control over data**, which leaves half of hypothesis H4
   untested.
"""


def main():
    df = pd.read_csv(CSV)

    groups, order = {}, []
    for c in df.columns:
        if c.startswith("Unnamed") or c.startswith(SKIP):
            continue
        if "[" in c and c.rstrip().endswith("]"):
            stem = c.split("[", 1)[0].strip()
            opt = c.split("[", 1)[1].rstrip("]").strip()
        else:
            stem, opt = c.strip(), None
        if stem not in groups:
            groups[stem] = []
            order.append(stem)
        groups[stem].append((c, opt))

    out = io.StringIO()
    out.write(HEADER)

    qn = 0
    for stem in order:
        qn += 1
        cols = groups[stem]
        out.write(f"### Q{qn}. {stem}\n\n")

        if len(cols) == 1 and cols[0][1] is None:
            c = cols[0][0]
            vals = [str(v) for v in df[c].dropna().unique()]
            code = ""
            if stem in EXCLUDED:
                code = "  \n`(no code - excluded from analysis, see faults below)`"
            if is_numeric_dtype(df[c]) or len(vals) > 12:
                out.write(f"_Open response. {len(vals)} distinct answers in the export._{code}\n\n")
            else:
                out.write(f"Response options observed:{code}\n\n")
                for v in sorted(vals):
                    out.write(f"- {v}\n")
                out.write("\n")
            continue

        multi = all(set(str(x) for x in df[c].dropna().unique()) <= {"Yes", "No"}
                    for c, _ in cols)
        if multi:
            out.write("Multi-select. Options offered:\n\n")
            for _, opt in cols:
                out.write(f"- {opt}\n")
            out.write("\n")
            continue

        out.write("Sub-items:\n\n")
        for c, opt in cols:
            label = opt if opt else "(main)"
            vals = [str(v) for v in df[c].dropna().unique()]
            code_txt = ""
            if label in ITEM_CODES:
                code, construct, role = ITEM_CODES[label]
                code_txt = f"`{code}` — *{construct}, {role}* — "
            elif label in DEVICE_CODES:
                code_txt = f"`{DEVICE_CODES[label]}` — *likelihood-to-try* — "
            if len(vals) <= 12 and not is_numeric_dtype(df[c]):
                out.write(f"- {code_txt}**{label}**\n"
                          f"  - options observed: {', '.join(sorted(vals))}\n")
            else:
                out.write(f"- {code_txt}**{label}**\n"
                          f"  - open response, {len(vals)} distinct answers\n")
        out.write("\n")

    out.write(FOOTER)
    for item, (code, construct, role) in ITEM_CODES.items():
        c = code.replace("_", r"\_")
        out.write(f"| `{c}` | {construct} | {role} | {item} |\n")
    for dev, code in DEVICE_CODES.items():
        c = code.replace("_", r"\_")
        out.write(f"| `{c}` | Likelihood-to-try | within-subject condition | {dev} |\n")
    out.write(FAULTS)

    open(OUT, "w", encoding="utf-8").write(out.getvalue())
    print(f"wrote {OUT}: {qn} questions, "
          f"{len(ITEM_CODES)} coded Likert items, {len(DEVICE_CODES)} device items")


if __name__ == "__main__":
    main()
