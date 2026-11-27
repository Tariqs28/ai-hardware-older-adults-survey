"""Rebuild the three supplementary workbooks correctly.

The previous literature workbook described each correction in a note column but
left the erroneous Title / Authors / Journal cells in place. This version writes
the VERIFIED bibliographic details into the data cells themselves, sourced from
references.bib (which is the file the paper actually compiles against), and drops
the two columns that cannot be trusted: the original "Verified?" flag, which
marked fabricated papers as verified, and the approximate citation counts.

Run:  python3 build_workbooks.py
"""

import re

import openpyxl
import pandas as pd
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
from scipy.stats import friedmanchisquare, mannwhitneyu, spearmanr

SRC_XLSX = "../9_Original_Materials/Original_Literature_Review_UNMODIFIED.xlsx"
SRC_CSV = "../2_Survey/Team2G_Survey_RawData.csv"
BIB = "../1_Paper/LaTeX_Source/references.bib"
OUT = ".."

HEAD_FILL = PatternFill("solid", fgColor="1F2933")
HEAD_FONT = Font(bold=True, color="FFFFFF", size=10)
OK_FILL = PatternFill("solid", fgColor="E7F2EA")
FIX_FILL = PatternFill("solid", fgColor="FDF3E3")
DROP_FILL = PatternFill("solid", fgColor="FBE9E7")
THIN = Side(style="thin", color="D6DADF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

# original row number -> (bibtex key, verification outcome, what was wrong,
#                         section of the paper that cites it)
KEEP = {
    1:  ("czaja2006factors", "CORRECTED", "Title was wrong: the real subtitle spells out the CREATE centre name. Author list was abbreviated and omitted Hertzog.", "2 Related Work - Attitudes"),
    2:  ("mitzner2019technology", "VERIFIED", "Correct as listed. Author list expanded from 'et al.' to all seven.", "2 Related Work - Attitudes"),
    3:  ("peek2014factors", "VERIFIED", "Correct as listed. Author list expanded from 'et al.' to all six.", "2 Related Work - Attitudes"),
    4:  ("smarr2014domestic", "CORRECTED", "Author order was wrong: Mitzner is second author, Prakash fourth.", "2 Related Work - Attitudes"),
    5:  ("pradhan2019phantom", "CORRECTED", "'Mehta' is not an author of this paper; the real third author is Lazar. Year is 2019, not 2020. Venue is PACM HCI 3(CSCW) Article 214, not CSCW proceedings.", "2 Related Work - Attitudes"),
    6:  ("kim2021exploring", "CORRECTED", "Not a CHI paper and the title was wrong. Real record is a longitudinal study in Computers in Human Behavior 124:106914.", "2 Related Work - Attitudes"),
    9:  ("vaportzis2017older", "VERIFIED", "Correct as listed.", "2 Related Work - Barriers"),
    10: ("knowles2018wisdom", "VERIFIED", "Correct as listed.", "2 Related Work - Barriers; 4.3 Qualitative"),
    11: ("seifert2021double", "VERIFIED", "Correct as listed.", "2 Related Work - Barriers"),
    12: ("hill2015older", "CORRECTED", "Journal, volume and pages were wrong. Real record is Computers in Human Behavior 48:415-423, not Information, Communication & Society. First author's given name is Rowena.", "2 Related Work - Barriers"),
    14: ("seifert2019designing", "CORRECTED", "Journal and volume were wrong. Real record is Frontiers in Psychiatry 10:568; the cited Frontiers in Medicine 6:133 is an unrelated paper on frailty.", "2 Related Work - Barriers"),
    15: ("luger2016like", "VERIFIED", "Correct as listed.", "2 Related Work - Design"),
    16: ("nurgalieva2020security", "CORRECTED", "No Nurgalieva cognitive-accessibility review exists; IJHCS 131:51-66 is a different paper entirely. The real Nurgalieva scoping review is on mHealth security in IEEE Access, with Doherty as third author, not Dragicevic.", "2 Related Work - Privacy"),
    17: ("liao2020questioning", "VERIFIED", "Correct as listed.", "2 Related Work - Design"),
    18: ("mannheim2019inclusion", "VERIFIED", "Correct as listed. Author list expanded from 'et al.' to all seven.", "2 Related Work - Design"),
    19: ("portet2013design", "VERIFIED", "Correct as listed. Author list expanded: Roux and Meillon added.", "2 Related Work - Design"),
    20: ("abdi2018scoping", "VERIFIED", "Correct as listed.", "2 Related Work - Health"),
    21: ("yusif2016older", "VERIFIED", "Correct as listed.", "2 Related Work - Health"),
    22: ("piau2019current", "CORRECTED", "Article number is e12785, not e13487. Co-authors 'Lepage' and 'Rouanet' are not on this paper; the real co-authors are Wild, Mattek and Kaye.", "2 Related Work - Health"),
    24: ("cesta2016long", "CORRECTED", "Journal, volume and pages were wrong. Real record is Int. J. Social Robotics 8(3):421-441, not J. Intelligent & Robotic Systems 81(1):57-79.", "2 Related Work - Health"),
    25: ("nickelsen2019infrastructure", "CORRECTED", "The cited title does not exist. The nearest real Nickelsen paper in this journal is on telecare infrastructure, 41(1):67-80, published 2019.", "2 Related Work - Health"),
    26: ("zubatsky2020using", "CORRECTED", "Journal, volume and pages were wrong. Real record is J. American Geriatrics Society 68(8):1678-1679.", "2 Related Work - Health"),
    27: ("frik2019privacy", "VERIFIED", "Correct as listed. Author list expanded from three to all six.", "2 Related Work - Privacy; 3.1 Hypotheses; 5.1 Discussion"),
    29: ("draper2017ethical", "VERIFIED", "Correct as listed.", "2 Related Work - Privacy"),
    34: ("broady2010comparison", "CORRECTED", "Journal, volume and pages were wrong. Real record is British Journal of Educational Technology 41(3):473-485, not Educational Gerontology 36(11).", "2 Related Work - Privacy"),
    35: ("chopik2016benefits", "VERIFIED", "Correct as listed.", "2 Related Work - Health"),
    36: ("cotten2014internet", "VERIFIED", "Correct as listed. Note the DOI is gbu018; the adjacent gbt109 is a different paper.", "2 Related Work - Health"),
    37: ("arning2009different", "CORRECTED", "The cited title does not exist and no Ziefle item appears in Stud. Health Technol. Inform. vol. 150. The real record is a Springer LNCS chapter from USAB 2009.", "2 Related Work - Framework"),
    38: ("lutz2021privacy", "CORRECTED", "The cited title and locator do not exist; that DOI belongs to an unrelated paper in a different volume. The real Lutz & Newlands paper is on smart-speaker privacy in The Information Society 37(3):147-162.", "2 Related Work - Privacy; 3.2 Instrument; 5.1 Discussion"),
    39: ("nymberg2019having", "CORRECTED", "Journal and locator were wrong. Real record is Scandinavian J. Primary Health Care 37(1):41-52. First author's surname is Milos Nymberg.", "2 Related Work - Barriers"),
}

REMOVED = {
    7:  ("NO SUCH PUBLICATION", "European Journal of Information Systems 29(3) contains no such article, and no Guo 2020 UTAUT2 smart-health-monitoring paper exists in Crossref, PubMed or any publisher index."),
    8:  ("NO SUCH PUBLICATION", "Innovation in Aging 4(Suppl. 1) is a real GSA abstract supplement but contains no such abstract. 'Fair' and 'Xu' do not appear as Dahlke co-authors on any record."),
    13: ("NO SUCH PUBLICATION", "The Gerontologist 61(4) is a themed issue on the long-term care workforce containing no Mitzner article, and pages 586-596 do not align with any article boundary in that issue."),
    23: ("NO SUCH PUBLICATION", "A PubMed title search returns zero results in any journal or year, and Gerontology 68(4) pages 365-373 are unoccupied."),
    30: ("NO SUCH PUBLICATION", "Frennert has no publication in Disability and Rehabilitation: Assistive Technology vol. 15, and pages 736-743 fall inside a different article. No substitute exists."),
    40: ("NO SUCH PUBLICATION", "IJERPH 18(2):495 is an unrelated paper validating an Indian health-literacy questionnaire. No such Mannheim survey paper exists."),
    31: ("EXCLUDED - GREY LITERATURE", "Pew Research Center report. Real and citable, but not peer-reviewed, so excluded from the paper's bibliography by decision."),
    32: ("EXCLUDED - GREY LITERATURE", "Pew Research Center report. Real and citable, but not peer-reviewed, so excluded from the paper's bibliography by decision."),
    33: ("EXCLUDED - GREY LITERATURE", "Pew Research Center report. Real and citable, but not peer-reviewed, so excluded from the paper's bibliography by decision."),
}

ADDED = {
    "venkatesh2003user": ("Attitudes & Acceptance", "Theory synthesis with four longitudinal field studies",
                          "Four organisations, longitudinal",
                          "Performance expectancy, effort expectancy, social influence, facilitating conditions",
                          "Consolidates eight acceptance models into UTAUT; age moderates the core relationships",
                          "Developed for organisational IT adoption, not consumer AI hardware",
                          "UTAUT; acceptance; behavioural intention; moderators",
                          "Added during verification: the paper's theoretical framework, absent from the original sheet",
                          "2 Related Work - Framework; 3 Methodology"),
    "schlomann2020use": ("Barriers & Challenges", "Cross-sectional survey", "Oldest-old sample",
                         "ICT device use, loneliness, anomie, autonomy",
                         "ICT use among the oldest-old is associated with autonomy and lower anomie",
                         "Covers ICT generally rather than AI-specific hardware",
                         "oldest-old; ICT; loneliness; autonomy",
                         "Added during verification: covers the oldest-old gap the original sheet asserted but did not source",
                         "3.4 Participants; 5.3 Limitations"),
    "oconnor2016understanding": ("Survey Methodology", "Systematic review of qualitative studies", "19 studies",
                                 "Engagement, recruitment, digital access",
                                 "Recruitment channel systematically shapes who participates in digital health research",
                                 "Not AI-specific and predates current AI hardware",
                                 "recruitment; engagement; digital health; systematic review",
                                 "Added during verification: sources the online-recruitment limitation",
                                 "3.1 Design; 5.3 Limitations"),
}

ANCHOR_KEYS = ["broadbent2024elliq", "brewer2022alexa", "mohammad2023enhanced",
               "vordenberg2024investigating", "chen2024enhancing",
               "papalamprakopoulou2024ai"]
ANCHOR_META = {
    "broadbent2024elliq": ("AI care companion", "Emotional - perceived intrusiveness of proactive prompting",
                           "CORRECTED: 'Rebecca Kerse' and 'Ngaire Kerse' are not authors of this paper. Real author list restored."),
    "brewer2022alexa": ("AI voice assistant", "Privacy - trust in health-data handling",
                        "CORRECTED: title was truncated. The full title ends '..., it would cry'."),
    "mohammad2023enhanced": ("AI fall-detection band", "Usability - false alarms undermining reliance",
                             "CORRECTED: first author is Zabir Mohammad, not 'Zain'. The slide deck's attribution to 'Al-Hussaini et al. (2023)' is a fabrication; no such paper exists."),
    "vordenberg2024investigating": ("AI medication assistant", "Trust - conditional on how advice is framed",
                                    "CORRECTED: subtitle is 'Vignette-Based Experimental Survey'."),
    "chen2024enhancing": ("AI home activity sensors", "Privacy - perceived continuous sensing",
                          "VERIFIED as cited. Full author list supplied."),
    "papalamprakopoulou2024ai": ("AI cardiac smartwatch", "Emotional - anxiety from false positives",
                                 "CORRECTED: title carries the subtitle 'current status and future perspectives'. Note this is a review, not a primary study."),
}


# ---------------------------------------------------------------- bib parsing
def parse_bib(path):
    text = open(path, encoding="utf-8").read()
    entries = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", text, re.S):
        kind, key, body = m.group(1), m.group(2).strip(), m.group(3)
        fields = {}
        for fm in re.finditer(r"(\w+)\s*=\s*\{(.*?)\}\s*,?\s*(?=\n\s*\w+\s*=|\s*$)",
                              body, re.S):
            fields[fm.group(1).lower()] = " ".join(fm.group(2).split())
        entries[key] = {"type": kind, **fields}
    return entries


def clean(s):
    """Convert LaTeX markup in a bib field to plain Unicode for a spreadsheet."""
    if not s:
        return ""
    s = s.replace("``", "\u201c").replace("''", "\u201d")
    accents = {"'": "\u0301", '"': "\u0308", "`": "\u0300", "^": "\u0302",
               "~": "\u0303", "c": "\u0327", "v": "\u030c", "u": "\u0306",
               ".": "\u0307", "=": "\u0304"}
    def repl(m):
        acc, letter = m.group(1), m.group(2)
        import unicodedata
        return unicodedata.normalize("NFC", letter + accents.get(acc, ""))
    # Handles {\'e}  {\'{e}}  {\c c}  {\c{c}}  \'e  \"o  and the \c{c} form.
    s = re.sub(r"\{\\([\'\"`^~=.])\s*\{?([a-zA-Z])\}?\}", repl, s)
    s = re.sub(r"\{\\([cvu])\s*\{?([a-zA-Z])\}?\}", repl, s)
    s = re.sub(r"\\([\'\"`^~=.])\s*\{?([a-zA-Z])\}?", repl, s)
    s = re.sub(r"\\([cvu])\s+\{?([a-zA-Z])\}?", repl, s)
    s = s.replace("\\&", "&").replace("\\ldots", "...")
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{", "").replace("}", "")
    return " ".join(s.split())


def authors_of(e):
    return clean(e.get("author", "")).replace(" and ", "; ")


def venue_of(e):
    parts = []
    if e.get("journal"):
        parts.append(clean(e["journal"]))
    elif e.get("booktitle"):
        parts.append(clean(e["booktitle"]))
    if e.get("volume"):
        v = e["volume"]
        if e.get("number"):
            v += f"({e['number']})"
        parts.append(v)
    if e.get("articleno"):
        parts.append(f"Article {e['articleno']}")
    elif e.get("pages"):
        parts.append(e["pages"].replace("--", "-"))
    return ", ".join(parts)


# ------------------------------------------------------------------- styling
def finish(ws, widths, table_name=None, freeze="A2"):
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for cell in ws[1]:
        cell.fill = HEAD_FILL
        cell.font = HEAD_FONT
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 34
    ws.freeze_panes = freeze
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = BORDER
    if table_name and ws.max_row > 1:
        ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"
        t = Table(displayName=table_name, ref=ref)
        t.tableStyleInfo = TableStyleInfo(name="TableStyleLight1",
                                          showRowStripes=False)
        ws.add_table(t)


def tint(ws, row, fill):
    for cell in ws[row]:
        cell.fill = fill


# --------------------------------------------------------------- workbook 1
def build_literature(bib):
    src = openpyxl.load_workbook(SRC_XLSX, data_only=True)["Literature Table"]
    original = {int(r[0]): list(r)
                for r in src.iter_rows(min_row=2, max_row=41, values_only=True)}

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Literature Table"
    ws.append(["No.", "BibTeX key", "Authors (verified)", "Year (verified)",
               "Title (verified)", "Venue (verified)", "DOI", "Category",
               "Method", "Sample", "Key measures", "Main findings",
               "Research gap", "Keywords", "Verification outcome",
               "What was wrong in the original entry",
               "Related Work Categorization", "Cited in paper"])

    n = 0
    for row_no in sorted(KEEP):
        key, outcome, note, section = KEEP[row_no]
        e = bib[key]
        o = original[row_no]
        n += 1
        ws.append([row_no, key, authors_of(e), int(e["year"]), clean(e["title"]),
                   venue_of(e), e.get("doi", ""), o[6], o[7], o[8], o[9],
                   o[10], o[11], o[14], outcome, note, section, "yes"])
        tint(ws, ws.max_row, OK_FILL if outcome == "VERIFIED" else FIX_FILL)

    for key, meta in ADDED.items():
        e = bib[key]
        n += 1
        ws.append(["added", key, authors_of(e), int(e["year"]), clean(e["title"]),
                   venue_of(e), e.get("doi", ""), meta[0], meta[1], meta[2],
                   meta[3], meta[4], meta[5], meta[6], "ADDED", meta[7],
                   meta[8], "yes"])
        tint(ws, ws.max_row, OK_FILL)

    finish(ws, [6, 24, 40, 9, 52, 40, 26, 20, 26, 18, 30, 38, 32, 26, 14, 60,
                28, 10], "LiteratureTable")

    ws2 = wb.create_sheet("Device Anchor Studies")
    ws2.append(["BibTeX key", "Authors (verified)", "Year", "Title (verified)",
                "Venue (verified)", "DOI", "Device condition",
                "Documented barrier", "Verification outcome", "Cited in paper"])
    for key in ANCHOR_KEYS:
        e = bib[key]
        cond, barrier, note = ANCHOR_META[key]
        ws2.append([key, authors_of(e), int(e["year"]), clean(e["title"]),
                    venue_of(e), e.get("doi", ""), cond, barrier, note, "yes"])
        tint(ws2, ws2.max_row,
             OK_FILL if note.startswith("VERIFIED") else FIX_FILL)
    finish(ws2, [24, 44, 8, 54, 34, 26, 22, 34, 62, 10], "AnchorStudies")

    ws3 = wb.create_sheet("Removed Entries")
    ws3.append(["No.", "Authors as listed", "Year as listed",
                "Title as listed", "Venue as listed", "Outcome",
                "Evidence for removal"])
    for row_no in sorted(REMOVED):
        outcome, evidence = REMOVED[row_no]
        o = original[row_no]
        ws3.append([row_no, o[1], o[2], o[4], o[5], outcome, evidence])
        tint(ws3, ws3.max_row,
             DROP_FILL if outcome.startswith("NO SUCH") else FIX_FILL)
    finish(ws3, [6, 30, 10, 52, 34, 26, 78], "RemovedEntries")

    ws4 = wb.create_sheet("Summary")
    ws4.append(["Metric", "Count", "Note"])
    for label, count, note in [
        ("Rows in the original literature table", 40, ""),
        ("Verified as originally listed", sum(1 for v in KEEP.values() if v[1] == "VERIFIED"),
         "Some author lists expanded from 'et al.' to the full list."),
        ("Real papers with wrong details, now corrected", sum(1 for v in KEEP.values() if v[1] == "CORRECTED"),
         "Title, journal, volume, pages, year or authors were wrong. The corrected values are in this workbook."),
        ("Removed: no such publication exists", sum(1 for v in REMOVED.values() if v[0].startswith("NO SUCH")), ""),
        ("Removed: grey literature, not peer-reviewed", sum(1 for v in REMOVED.values() if v[0].startswith("EXCLUDED")),
         "Three Pew Research Center reports."),
        ("Papers added during verification", len(ADDED), ""),
        ("Device anchor studies (separate sheet)", len(ANCHOR_KEYS),
         "Not part of the original 40; five of six needed correction."),
        ("Total references in the paper's bibliography", 39,
         "Every one cited; every citation resolves."),
    ]:
        ws4.append([label, count, note])
    finish(ws4, [50, 8, 76], "SummaryTable")

    ws5 = wb.create_sheet("Method")
    ws5.append(["Aspect", "Detail"])
    for a, b in [
        ("Standard applied", "Locator-level verification: an article must actually exist at the stated volume, issue and page range, with the stated authors. Author-name checks alone do not catch the error pattern found here."),
        ("Sources", "Crossref DOI records, PubMed and Europe PMC, ACM Digital Library, USENIX proceedings, dblp, and publisher pages (MDPI, Springer, Elsevier, Wiley, Frontiers, Oxford University Press, JMIR)."),
        ("Error pattern found", "Real researchers in the correct subfield, with plausible titles attached to plausible but unoccupied volume and page locators. This survives casual review and author-name spot checks."),
        ("Columns dropped from the original", "'Verified?' was removed because it marked several non-existent papers as verified and cannot be relied on. 'Citations (approx.)' was removed because the counts are unsourced and change continuously."),
        ("Columns retained from the original", "Category, Method, Sample, Key measures, Main findings, Research gap and Keywords are the team's own analysis and are carried over unchanged."),
        ("Columns added", "BibTeX key, verified Authors / Year / Title / Venue / DOI, verification outcome, what was wrong, Related Work Categorization, and whether the paper is cited."),
        ("Source of the verified details", "references.bib, the file the paper compiles against, so the workbook and the paper cannot drift apart."),
        ("Unmodified original", "Kept alongside this file for comparison; see the Original Materials folder."),
    ]:
        ws5.append([a, b])
    finish(ws5, [34, 108], "MethodTable")

    path = f"{OUT}/3_Literature_Review/Team2G_Literature_Review_Corrected.xlsx"
    wb.save(path)
    print(f"  literature: {n} rows ({len(KEEP)} kept, {len(ADDED)} added), "
          f"{len(REMOVED)} removed, {len(ANCHOR_KEYS)} anchors -> {path}")


# --------------------------------------------------------------- workbook 2
CODES = [
    ("T1", "Prior positive experience lowers resistance",
     "Respondent cites previous hands-on use of a similar device as the reason for their interest."),
    ("T2", "Perceived cognitive or social benefit motivates",
     "Respondent frames the device as supporting learning, understanding or communication."),
    ("T3", "Redundancy aversion drives reluctance",
     "Respondent objects to acquiring another object they expect not to use."),
    ("T4", "Anticipated age-related need motivates",
     "Respondent cites their own ageing as the reason the device would help."),
    ("T5", "Anticipated health risk or fear of isolation motivates",
     "Respondent cites an expected health event, or being alone and frightened, as the driver of interest."),
]


def build_qualitative():
    df = pd.read_csv(SRC_CSV)
    d = df[df["Last page"].eq(10)
           & df["Are you 65 years of age or older?"].eq("Yes")]
    col = "Optional: what is the main reason for your choice?"
    ft = d[["Response ID", col]].dropna(subset=[col])

    assign = {13: "T1", 18: "T2", 30: "T3", 49: "T4", 54: "T5", 55: "T5"}
    quoted = {13: "yes", 18: "yes", 30: "yes", 49: "yes", 54: "no", 55: "yes"}
    labels = {c: l for c, l, _ in CODES}

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Coded Responses"
    ws.append(["Response ID", "Verbatim response (exactly as submitted)",
               "Code", "Theme", "Quoted in the paper"])
    for _, r in ft.iterrows():
        rid = int(r["Response ID"])
        code = assign[rid]
        ws.append([rid, r[col].strip(), code, labels[code], quoted[rid]])
    finish(ws, [12, 68, 8, 46, 18], "CodedResponses")
    assert ws.max_row - 1 == 6, "expected exactly 6 free-text responses"

    ws2 = wb.create_sheet("Code Frame")
    ws2.append(["Code", "Theme", "Definition", "Response IDs coded", "n"])
    for code, label, definition in CODES:
        hits = [str(r) for r, c in assign.items() if c == code]
        ws2.append([code, label, definition, ", ".join(hits), len(hits)])
    finish(ws2, [8, 46, 76, 20, 6], "CodeFrame")

    ws3 = wb.create_sheet("Response x Code Matrix")
    ws3.append(["Response ID"] + [c for c, _, _ in CODES] + ["Total"])
    for rid in sorted(assign):
        row = [1 if assign[rid] == c else 0 for c, _, _ in CODES]
        ws3.append([rid] + row + [sum(row)])
    ws3.append(["Total"] + [sum(1 for v in assign.values() if v == c)
                            for c, _, _ in CODES] + [len(assign)])
    finish(ws3, [14] + [8] * len(CODES) + [8], "CodeMatrix")

    ws4 = wb.create_sheet("Method & Caveats")
    ws4.append(["Aspect", "Detail"])
    for a, b in [
        ("Item", "Optional free text: “what is the main reason for your choice?”"),
        ("Population", "Analysis sample n = 41 (confirmed 65 or older and reached the final survey page)."),
        ("Responses", "6 of 41 respondents completed the item, a 14.6% response rate on an optional question."),
        ("Analysis", "Thematic reading. Codes were derived inductively from the six responses; each response carries a single code."),
        ("Saturation", "NOT reached. With six responses this code frame illustrates reasoning present in the sample; it is not a saturated account of the range of views held."),
        ("Frequency claims", "None are made anywhere in the paper. Counts here describe these six responses only and must not be generalised."),
        ("Verbatim policy", "Responses appear exactly as submitted, including spelling errors. Quotations in the paper normalise spelling only, without altering meaning."),
        ("Notable absence", "Neither privacy nor data handling is mentioned in any of the six responses, consistent with the null correlation between the privacy item and adoption intention (r = .07, p = .655)."),
        ("Response 54", "Coded T5 but not quoted in the paper; the paper quotes response 55 for that theme."),
    ]:
        ws4.append([a, b])
    finish(ws4, [22, 112], "QualMethod")

    path = f"{OUT}/4_Qualitative_Evaluation/Team2G_Qualitative_Coding.xlsx"
    wb.save(path)
    print(f"  qualitative: 6 responses, {len(CODES)} codes -> {path}")


# --------------------------------------------------------------- workbook 3
def build_quantitative():
    df = pd.read_csv(SRC_CSV)
    d = df[df["Last page"].eq(10)
           & df["Are you 65 years of age or older?"].eq("Yes")].copy()
    assert len(d) == 41

    LIK7 = {"Very unlikely": 1, "Unlikely": 2, "Somewhat unlikely": 3,
            "Not sure": 4, "Somewhat likely": 5, "Likely": 6, "Very likely": 7}
    AGR7 = {"Strongly disagree": 1, "Disagree": 2, "Somewhat disagree": 3,
            "Neither agree nor disagree": 4, "Somewhat agree": 5, "Agree": 6,
            "Strongly agree": 7}
    P = "Please rate how much you agree with each statement. "
    DEV = "How likely would you be to try each of these devices in your own home? [{}]"
    devices = ["AI medication assistant", "AI fall-detection band or pendant",
               "AI voice assistant", "AI cardiac smartwatch",
               "AI care companion", "AI home activity sensors"]
    items = [
        ("FC1", "Facilitating conditions: resources and support", "[I have the resources and support I would need to use an AI device.]"),
        ("EE2", "Effort expectancy: ease of use once understood", "[I would find an AI device easy to use once I understood how it works.]"),
        ("SI2", "Social influence: endorsement by a health professional", "[A doctor, nurse or other healthcare professional I trust would encourage me to use AI devices.]"),
        ("SI1", "Social influence: endorsement by family and friends", "[People who are important to me (family, friends) think I should use AI devices.]"),
        ("EE1", "Effort expectancy: ease of learning", "[Learning to use an AI device would be easy for me.]"),
        ("TR1", "Trust: device works correctly when needed", "[I would trust an AI device to work correctly when I really needed it.]"),
        ("FC2", "Facilitating conditions: help would be available", "[If I had a problem with an AI device, help would be available to me.]"),
        ("PE1", "Performance expectancy: manage health or safety", "[An AI device would make it easier for me to manage daily health or safety needs.]"),
        ("PE2", "Performance expectancy: stay independent", "[Using an AI device would help me stay independent.]"),
        ("AX1", "Anxiety: feels apprehensive or uneasy", "[I feel apprehensive or uneasy about using AI devices.]"),
        ("B_PRIV", "Privacy barrier: who can access collected data", "[I am concerned about who could see or access the information an AI device collects about me.]"),
        ("B_COST", "Cost barrier: purchase, installation, maintenance", "[The cost of buying, installing or maintaining an AI device would be a barrier for me.]"),
        ("B_EMO", "Emotional barrier: labelled as frail or unwell", "[Using an AI device would make me feel less independent, or labelled as frail or unwell.]"),
        ("B_USE", "Usability barrier: small text, buttons, unclear sound", "[Physical aspects (small text, small buttons, unclear sounds) would make an AI device difficult for me to use.]"),
    ]

    def pfmt(p):
        return "< .001" if p < 0.001 else f"{p:.3f}".lstrip("0")

    wb = openpyxl.Workbook()

    ws = wb.active
    ws.title = "Device Ratings"
    ws.append(["Device condition", "n", "Mean", "SD", "Median", "IQR",
               "% unlikely (1-3)", "% not sure (4)", "% likely (5-7)"])
    scores = {}
    for dv in devices:
        x = d[DEV.format(dv)].map(LIK7).astype(float)
        scores[dv] = x
        ws.append([dv, int(x.notna().sum()), round(x.mean(), 2),
                   round(x.std(), 2), x.median(),
                   f"{x.quantile(.25):.0f}-{x.quantile(.75):.0f}",
                   round(x.between(1, 3).mean() * 100, 1),
                   round(x.eq(4).mean() * 100, 1),
                   round(x.between(5, 7).mean() * 100, 1)])
    finish(ws, [36, 6, 8, 8, 9, 10, 16, 15, 15], "DeviceRatings")

    ws2 = wb.create_sheet("Correlations with BI1")
    ws2.append(["Code", "Construct", "Spearman r", "p (exact)", "p",
                "Significant at .05", "Item mean", "Item SD",
                "In Figure 3 of the paper"])
    bi1 = d[P + "[I intend to try or use an AI device in the near future.]"].map(AGR7).astype(float)
    rows = []
    for code, label, item in items:
        x = d[P + item].map(AGR7).astype(float)
        m = x.notna() & bi1.notna()
        r, p = spearmanr(x[m], bi1[m])
        rows.append((code, label, r, p, x.mean(), x.std()))
    for code, label, r, p, mu, sd in sorted(rows, key=lambda t: -t[2]):
        ws2.append([code, label, round(r, 4), round(p, 6), pfmt(p),
                    "yes" if p < .05 else "no", round(mu, 2), round(sd, 2),
                    "yes"])
        tint(ws2, ws2.max_row, OK_FILL if p < .05 else FIX_FILL)
    x = d[P + "[I would recommend an AI device to another older adult.]"].map(AGR7).astype(float)
    m = x.notna() & bi1.notna()
    r, p = spearmanr(x[m], bi1[m])
    ws2.append(["BI2", "Behavioural intention: would recommend to another older adult",
                round(r, 4), round(p, 8), pfmt(p), "yes", round(x.mean(), 2),
                round(x.std(), 2),
                "no - excluded as a parallel measure of intention, not a predictor"])
    finish(ws2, [10, 50, 12, 12, 10, 16, 11, 10, 46], "Correlations")

    ws3 = wb.create_sheet("Statistical Tests")
    ws3.append(["Test", "Statistic", "df", "p (exact)", "p", "Effect size",
                "Groups / note"])
    st = friedmanchisquare(*[scores[dv] for dv in devices])
    ws3.append(["Friedman: likelihood-to-try across the six devices",
                round(st.statistic, 4), 5, round(st.pvalue, 6),
                pfmt(st.pvalue), f"Kendall W = {st.statistic / (41 * 5):.3f}",
                "n = 41, within-subject, ordinal"])
    aw = d['Before today, had you heard of "AI" or "smart" devices?']
    g1 = bi1[aw.str.startswith("Yes", na=False)]
    g2 = bi1[aw.str.startswith("No", na=False)]
    u, p = mannwhitneyu(g1, g2, alternative="two-sided")
    ws3.append(["Mann-Whitney U: adoption intention by prior AI awareness",
                round(u, 1), "", round(p, 6), pfmt(p),
                f"rank-biserial = {abs(1 - 2 * u / (len(g1) * len(g2))):.3f}",
                f"aware n={len(g1)}, M={g1.mean():.2f}, SD={g1.std():.2f}; "
                f"new n={len(g2)}, M={g2.mean():.2f}, SD={g2.std():.2f}"])
    d42 = df[df[[DEV.format(x) for x in devices]].notna().all(axis=1)]
    s42 = friedmanchisquare(*[d42[DEV.format(dv)].map(LIK7).astype(float)
                              for dv in devices])
    ws3.append(["Friedman: sensitivity under the looser n = 42 inclusion rule",
                round(s42.statistic, 4), 5, round(s42.pvalue, 6),
                pfmt(s42.pvalue), "",
                "n = 42. Device ordering and every conclusion unchanged."])
    s26 = friedmanchisquare(*[d.head(26)[DEV.format(dv)].map(LIK7).astype(float)
                              for dv in devices])
    ws3.append(["Friedman: interim analysis at n = 26 (for comparison)",
                round(s26.statistic, 4), 5, round(s26.pvalue, 6),
                pfmt(s26.pvalue), "",
                "Not significant at n = 26. Illustrates small-sample instability."])
    finish(ws3, [52, 11, 5, 12, 10, 24, 56], "StatTests")

    ws4 = wb.create_sheet("Categorical Items")
    ws4.append(["Question", "Response", "n", "% of 41"])
    for q, colname in [
        ("Greatest single barrier", "Overall, which single type of barrier concerns you the most?"),
        ("Most trusted recommendation source", "Who would you trust most to recommend an AI device for you?"),
        ("Likelihood of trying a device within 12 months", "Overall, how likely are you to try at least one AI device in the next 12 months?"),
        ("Device would try first", "Which device would you be most willing to try first?"),
        ("Preferred trial length", "How long would you want to try an AI device before deciding whether to keep using it?"),
    ]:
        vc = d[colname].value_counts(dropna=False)
        for val, cnt in vc.items():
            ws4.append([q, "(not answered)" if pd.isna(val) else str(val),
                        int(cnt), round(cnt / 41 * 100, 1)])
    finish(ws4, [46, 46, 6, 10], "Categorical")

    ws5 = wb.create_sheet("Demographics")
    ws5.append(["Characteristic", "Category", "n", "% of 41"])
    single = [("Age group", "Which age group are you in?"),
              ("Gender", "How do you describe your gender?"),
              ("Living situation", "What best describes your current living situation?"),
              ("Self-rated health", "How would you describe your general health?"),
              ("Internet use", "How often do you use the internet?"),
              ("Prior AI awareness", 'Before today, had you heard of "AI" or "smart" devices?')]
    for label, colname in single:
        for val, cnt in d[colname].value_counts().items():
            ws5.append([label, str(val), int(cnt), round(cnt / 41 * 100, 1)])
    for label, prefix in [("Functional limitation", "Do any of the following"),
                          ("Device used", "Which of these do you use"),
                          ("Device class heard of", "Before today, which of these devices"),
                          ("Support wanted after setup", "What kind of support")]:
        for c in d.columns:
            if c.startswith(prefix) and "[" in c:
                opt = c.split("[", 1)[1].rstrip("]")
                cnt = int(d[c].eq("Yes").sum())
                if cnt:
                    ws5.append([label, opt, cnt, round(cnt / 41 * 100, 1)])
    finish(ws5, [28, 52, 6, 10], "Demographics")

    ws6 = wb.create_sheet("Sample Definition")
    ws6.append(["Step", "n", "Note"])
    for step, cnt, note in [
        ("Raw responses in the LimeSurvey export", 56, ""),
        ("Excluded: age-eligibility question unanswered", 5, ""),
        ("Excluded: answered 'No' to being 65 or older", 2,
         "Both were correctly routed past the substantive items. Their records contain no age group, no Likert answers and no device ratings, so they contribute nothing to any analysis."),
        ("Confirmed eligible", 49, ""),
        ("Excluded: did not reach the final page of the instrument", 8, ""),
        ("ANALYSIS SAMPLE", 41, "Used for every statistic in the paper and in this workbook."),
        ("Alternative rule: all six device items answered", 42,
         "Friedman chi-square(5) = 23.11, p < .001. Device ordering and every conclusion unchanged."),
    ]:
        ws6.append([step, cnt, note])
    tint(ws6, 7, OK_FILL)
    finish(ws6, [52, 6, 88], "SampleDefinition")

    path = f"{OUT}/5_Quantitative_Results/Team2G_Quantitative_Results.xlsx"
    wb.save(path)
    print(f"  quantitative: 6 sheets -> {path}")


if __name__ == "__main__":
    bib = parse_bib(BIB)
    print(f"parsed {len(bib)} bib entries")
    build_literature(bib)
    build_qualitative()
    build_quantitative()
