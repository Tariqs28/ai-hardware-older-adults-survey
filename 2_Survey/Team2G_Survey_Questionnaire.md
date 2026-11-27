# Survey Instrument, as fielded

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

### Q1. By continuing with this survey, you confirm that you have read and understood the following information:   	Your participation in this survey is voluntary. 	This survey is anonymous. We do not collect information that directly identifies you. 	The information you provide will be used solely for the purposes of this research. 	Your responses will be processed in accordance with the EU General Data Protection Regulation (GDPR)  and applicable data protection laws. 	You may stop completing the survey at any time before submitting your responses. Once submitted, your responses cannot be withdrawn because they are anonymous and cannot be linked back to you. 	By selecting "I agree" or by proceeding with the survey, you consent to the anonymous processing of your survey responses for the purposes described above.

Response options observed:

- No
- Yes

### Q2. Are you 65 years of age or older?

Response options observed:

- No
- Yes

### Q3. Which age group are you in?

Response options observed:

- 65-69
- 70-74
- 75-79
- 80-84
- 85 or older

### Q4. How do you describe your gender?

Response options observed:

- Female
- Male
- other

### Q5. What best describes your current living situation?

Sub-items:

- **(main)**
  - options observed: I live alone, In assisted living or a care facility, Other
- **Other**
  - options observed: Home, With family , with family

### Q6. How would you describe your general health?

Response options observed:

- Fair
- Good
- Poor

### Q7. Do any of the following affect your daily activities? (tick all that apply)

Multi-select. Options offered:

- Difficulty with vision
- Difficulty with hearing
- Reduced hand strength or dexterity
- Memory difficulties
- Mobility limitations
- None of these

### Q8. Which of these do you use, even occasionally? (tick all that apply)

Multi-select. Options offered:

- Smartphone
- Tablet
- Computer or laptop
- Smart speaker (e.g., Alexa, Google Nest)
- Smartwatch or fitness band
- None of these

### Q9. How often do you use the internet?

Response options observed:

- Every day
- Never

### Q10. When learning a new device on my own, I feel confident.

Response options observed:  
`(no code - excluded from analysis, see faults below)`

- Extremely confident
- Fairly confident
- Moderately confident
- Not at all confident
- Slightly confident
- Somewhat unconfident
- Very confident

### Q11. Before today, had you heard of "AI" or "smart" devices?

Response options observed:

- No, this is new to me
- Yes, I know about AI

### Q12. Before today, which of these devices had you heard of? (tick all that apply)

Multi-select. Options offered:

- AI care companion
- AI voice assistant
- AI fall-detection band or pendant
- AI medication assistant
- AI home activity sensors
- AI cardiac smartwatch
- None of these

### Q13. Which of these have you ever used or tried yourself, even briefly? (tick all that apply)

Multi-select. Options offered:

- AI care companion
- AI voice assistant
- AI fall-detection band or pendant
- AI medication assistant
- AI home activity sensors
- AI cardiac smartwatch
- None of these

### Q14. Please rate how much you agree with each statement.

Sub-items:

- `PE1` — *Performance expectancy, predictor* — **An AI device would make it easier for me to manage daily health or safety needs.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `PE2` — *Performance expectancy, predictor* — **Using an AI device would help me stay independent.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `EE1` — *Effort expectancy, predictor* — **Learning to use an AI device would be easy for me.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `EE2` — *Effort expectancy, predictor* — **I would find an AI device easy to use once I understood how it works.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree
- `SI1` — *Social influence, predictor* — **People who are important to me (family, friends) think I should use AI devices.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `SI2` — *Social influence, predictor* — **A doctor, nurse or other healthcare professional I trust would encourage me to use AI devices.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `FC1` — *Facilitating conditions, predictor* — **I have the resources and support I would need to use an AI device.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `FC2` — *Facilitating conditions, predictor* — **If I had a problem with an AI device, help would be available to me.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree
- `TR1` — *Trust, predictor* — **I would trust an AI device to work correctly when I really needed it.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `AX1` — *Anxiety, predictor* — **I feel apprehensive or uneasy about using AI devices.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `BI1` — *Behavioural intention, DEPENDENT VARIABLE* — **I intend to try or use an AI device in the near future.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `BI2` — *Behavioural intention, reported but excluded from Figure 3* — **I would recommend an AI device to another older adult.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `B_USE` — *Usability barrier, predictor* — **Physical aspects (small text, small buttons, unclear sounds) would make an AI device difficult for me to use.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `B_PRIV` — *Privacy barrier, predictor* — **I am concerned about who could see or access the information an AI device collects about me.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `B_COST` — *Cost barrier, predictor* — **The cost of buying, installing or maintaining an AI device would be a barrier for me.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree
- `B_EMO` — *Emotional barrier, predictor* — **Using an AI device would make me feel less independent, or labelled as frail or unwell.**
  - options observed: Agree, Disagree, Neither agree nor disagree, Somewhat agree, Somewhat disagree, Strongly agree, Strongly disagree

### Q15. Overall, which single type of barrier concerns you the most?

Sub-items:

- **(main)**
  - options observed: Cost / access / maintenance, None of these concern me, Other
- **Other**
  - options observed: safety

### Q16. How likely would you be to try each of these devices in your own home?

Sub-items:

- `DEV_COMPANION` — *likelihood-to-try* — **AI care companion**
  - options observed: Likely, Not sure, Somewhat likely, Somewhat unlikely, Unlikely, Very likely, Very unlikely
- `DEV_VOICE` — *likelihood-to-try* — **AI voice assistant**
  - options observed: Likely, Not sure, Somewhat likely, Somewhat unlikely, Unlikely, Very likely, Very unlikely
- `DEV_FALL` — *likelihood-to-try* — **AI fall-detection band or pendant**
  - options observed: Likely, Not sure, Somewhat likely, Somewhat unlikely, Unlikely, Very likely, Very unlikely
- `DEV_MED` — *likelihood-to-try* — **AI medication assistant**
  - options observed: Likely, Not sure, Somewhat likely, Somewhat unlikely, Unlikely, Very likely, Very unlikely
- `DEV_SENSORS` — *likelihood-to-try* — **AI home activity sensors**
  - options observed: Likely, Not sure, Somewhat likely, Somewhat unlikely, Unlikely, Very likely, Very unlikely
- `DEV_WATCH` — *likelihood-to-try* — **AI cardiac smartwatch**
  - options observed: Likely, Not sure, Somewhat likely, Unlikely, Very likely, Very unlikely

### Q17. Overall, how likely are you to try at least one AI device in the next 12 months?

Response options observed:

- Likely
- Not sure
- Somewhat likely
- Somewhat unlikely
- Unlikely
- Very likely
- Very unlikely

### Q18. Who would you trust most to recommend an AI device for you?

Sub-items:

- **(main)**
  - options observed: Another older adult who already uses it, Nurse or other healthcare professional, Other
- **Other**
  - options observed: My family , My grandson

### Q19. What kind of support would help you keep using the device after setup? (tick all that apply)

Multi-select. Options offered:

- Printed step-by-step instructions with large text
- A short in-person training session
- A short video showing how to use it
- A phone number to call for help
- Regular check-ins from family or a caregiver
- No extra support would be needed
- Other

### Q20. How long would you want to try an AI device before deciding whether to keep using it?

Response options observed:

- About one month
- I would not want a trial
- Less than one week
- More than three months
- Not sure
- One to two weeks
- Two to three months

### Q21. Which device would you be most willing to try first?

Response options observed:

- AI Cardiac smartwatch
- AI care companion
- AI fall detection band or pendant
- AI home activity sensor
- AI medication assistant
- AI voice assistant
- I would not want to try any of these

### Q22. Optional: what is the main reason for your choice?

Response options observed:

- Alone feels very scared to me
- As I am getting old, this will be helpful for me
- Dont really want to buy more thing i do not use
- Interested in these because I have used Alexa before.
- This is will be good as we can expect cardic problem
- Thwse are helpfull for mw as learning, knowing, communication and understanding new things,. 

---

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
| `PE1` | Performance expectancy | predictor | An AI device would make it easier for me to manage daily health or safety needs. |
| `PE2` | Performance expectancy | predictor | Using an AI device would help me stay independent. |
| `EE1` | Effort expectancy | predictor | Learning to use an AI device would be easy for me. |
| `EE2` | Effort expectancy | predictor | I would find an AI device easy to use once I understood how it works. |
| `SI1` | Social influence | predictor | People who are important to me (family, friends) think I should use AI devices. |
| `SI2` | Social influence | predictor | A doctor, nurse or other healthcare professional I trust would encourage me to use AI devices. |
| `FC1` | Facilitating conditions | predictor | I have the resources and support I would need to use an AI device. |
| `FC2` | Facilitating conditions | predictor | If I had a problem with an AI device, help would be available to me. |
| `TR1` | Trust | predictor | I would trust an AI device to work correctly when I really needed it. |
| `AX1` | Anxiety | predictor | I feel apprehensive or uneasy about using AI devices. |
| `BI1` | Behavioural intention | DEPENDENT VARIABLE | I intend to try or use an AI device in the near future. |
| `BI2` | Behavioural intention | reported but excluded from Figure 3 | I would recommend an AI device to another older adult. |
| `B\_USE` | Usability barrier | predictor | Physical aspects (small text, small buttons, unclear sounds) would make an AI device difficult for me to use. |
| `B\_PRIV` | Privacy barrier | predictor | I am concerned about who could see or access the information an AI device collects about me. |
| `B\_COST` | Cost barrier | predictor | The cost of buying, installing or maintaining an AI device would be a barrier for me. |
| `B\_EMO` | Emotional barrier | predictor | Using an AI device would make me feel less independent, or labelled as frail or unwell. |
| `DEV\_COMPANION` | Likelihood-to-try | within-subject condition | AI care companion |
| `DEV\_VOICE` | Likelihood-to-try | within-subject condition | AI voice assistant |
| `DEV\_FALL` | Likelihood-to-try | within-subject condition | AI fall-detection band or pendant |
| `DEV\_MED` | Likelihood-to-try | within-subject condition | AI medication assistant |
| `DEV\_SENSORS` | Likelihood-to-try | within-subject condition | AI home activity sensors |
| `DEV\_WATCH` | Likelihood-to-try | within-subject condition | AI cardiac smartwatch |

## Known instrument faults

1. **Confidence item.** `When learning a new device on my own, I feel confident.`
   mixed non-comparable labels (Not at all / Slightly / Somewhat unconfident /
   Moderately / Fairly / Very / Extremely confident). These do not form an
   unambiguous ordinal scale, so the item carries no code and was excluded from
   analysis.
2. **Barrier items are generic.** B\_USE, B\_PRIV, B\_COST and B\_EMO ask about
   "an AI device" in general, while likelihood-to-try is recorded per device, so
   barrier salience cannot be attributed to an individual device condition.
3. **No per-device barrier or feature item** was fielded and no imagery was
   shown; likelihood-to-try is the only per-device measure collected.
4. **No item on perceived control over data**, which leaves half of hypothesis H4
   untested.
