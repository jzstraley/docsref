---
title: Note Writing
author: J. Austin Straley, DO
date: 2026-11-12
categories:
  - Medical Education
  - General
---

Every note I write I try to follow the same order: **Past, Present, Future.** What happened, where the patient is now, and what we're going to do about it. That order works for the note as a whole and for every problem in the A&P. Once you see it, it's hard to write any other way.

The reader I write for is the person picking this patient up at 3 AM who has never met them. They need to know three things fast: how we got here, what's going on right now, and what the plan is.

This isn't the only school of thought. Some health systems flipped the note to APSO (Assessment, Plan, Subjective, Objective) because most readers jump straight to the plan. When the University of Colorado surveyed its clinicians, most preferred APSO, saying it was faster to write and made data easier to find [8], [9]. Larry Weed, who invented the SOAP note, argued the opposite: starting with the data keeps the assessment honest [10]. The data-to-reasoning-to-plan chain is the whole point of the note. In an EHR that lets you click straight to the A&P, the reader who only wants the plan can still get there.

## Past: How We Got Here

### The opening line

The first sentence does the most work in the note. Age, sex, the cardiac history that matters, where they presented, when, and why.

> Mr. Smith is a 64 y/o M w/CAD s/p PCI w/DES to pLAD (03/12/2019), HFrEF 2/2 ICM w/LVEF 30-35% on TTE (07/22/2026), HTN, HLD, and CKD IIIb who originally presented to Example Hospital on 07/24/2026 w/CC of dyspnea.

A few deliberate cardiac choices:

- **Dates and LVEFs stay in the PMH.** "HFrEF" alone tells me almost nothing. "HFrEF 2/2 ICM w/LVEF 30-35% on TTE (07/22/2026)" tells me the etiology, the severity, the modality, and how stale the number is.
- **Only the history that matters.** Cardiac history and the comorbidities that change cardiac decisions. Not every diagnosis in the chart.
- **Confirmed diagnoses only.** The one-liner doesn't pick up new findings from this admission. Those go in the studies and the A&P.
- **On progress notes, it never changes.** The opening line is written once and carried forward all admission. If the LVEF changes, the new TTE shows up in the studies, not in a rewritten one-liner.

**What the societies say.** The HF labels follow the Universal Definition and Classification of Heart Failure (HFSA, HFA-ESC, JHFS): HFrEF is LVEF ≤40%, HFmrEF 41-49%, HFpEF ≥50%. HFimpEF needs all three of a baseline LVEF ≤40%, a ≥10-point increase, and a second LVEF >40% [1]. That last one gets misused constantly. A patient who goes from 25% to 35% is still HFrEF. ACC/AHA publish clinical data standards for the same reason: so a term means the same thing in every note, registry, and EHR [2], [3].

### The HPI

Forward chronological. Pre-presentation events, symptoms, initial workup, procedures, then why cardiology is involved. Short.

Two rules I don't bend:

- **Facts only.** No interpretation in the HPI. If I think the troponin is demand, that goes in the A&P where I can defend it. The HPI is the record of what happened.
- **Keep attribution.** "Patient reports," "wife reports," and "per outside records" stay that way. A reported diagnosis is not a confirmed diagnosis, and a scheduled cath is not a completed cath.

**What the societies say.** The American College of Physicians' position paper on documentation states that the primary purpose of a note is patient care through communication, not billing or defense. It also says copied-forward text should be reviewed, edited, and attested before it's reused [4]. Word choice matters as much as accuracy. Goddu et al. randomized 413 medical students and residents to read the same sickle cell vignette written in either stigmatizing or neutral language. The stigmatizing version produced worse attitudes toward the patient and less aggressive pain treatment [5]. Their neutral rewrite described how many pain crises the patient has per year and what he usually needs in the ED, instead of labeling him narcotic dependent and a frequent visitor. Write what happened, not a verdict on the person.

## Present: Where the Patient Is Now

### The encounter snapshot

The last paragraph of the HPI. Vitals, oxygen, EKG, the labs that matter, and the reason for consult. I pick the version that matches what actually happened (ED, outside transfer, or already inpatient) instead of forcing everyone through the ED template.

I don't write "afebrile," "on room air," "NAD," or "hemodynamically stable" unless someone actually documented it. Those phrases get autopiloted into notes constantly, and they're wrong just often enough to matter.

### Studies, newest first

> TTE (07/28/2026) LVEF 25-30%, G2DD, global hypokinesis w/inferolateral akinesis, mild MR, normal RV size and function

Modality, date, findings. One line each, newest at the top, because the most recent study is usually the one that drives today's decision. I don't add normal findings that weren't reported.

**What the societies say.** ASE's 2025 reporting guideline, the first full update since 2002, defines the core measurements, terminology, and abbreviations for TTE, TEE, and stress echo reports [6]. The 2020 AHA/ACC coronary revascularization data standards (developed with SCAI) do the same for cath and PCI, including coronary segment nomenclature [2]. Shorthand is only efficient if the next reader parses it the same way, so I stick to the terms those documents define.

### Progress notes: no retelling

The progress note assumes you know the admission. Paragraph one is the opening line plus every study and procedure done this admission, oldest first so the course reads in order. Paragraph two is the last 24 hours:

> No acute events overnight. Weaned off NE, starting Lasix. On RA. NSR 70s. Cr 1.8 from 2.2. UOP 2,400 mL/24h. Right radial access site without hematoma. Improving.

Fragments are fine. A full sentence about the urine output doesn't help anyone.

## Future: The Plan

### Inside each problem: Past, Present, Future again

Every problem runs the same order:

```
1. NSTEMI s/p PCI w/DES to mLAD (07/27/2026)
- Troponin: 45 to 210 to 380 to 290 (07/25/2026)        (Past: the data)
- Type 1 MI 2/2 mLAD ISR, now revascularized              (Present: what it means)
- Continue ASA 81 mg daily and ticagrelor 90 mg BID          (Future: what we do)
```

Data first, so the reader can check my reasoning. Then the reasoning. Then the plan, with a dose. A plan line without a dose is what leads to people being on aspirin 324 mg daily indefinitely.

Some things I try to avoid:

- **Filler.** "Monitor closely," "continue to monitor," "as above," "further management per primary." If I'm monitoring something, I say what and why.
- **Summarized trends.** Every troponin goes in, in order. "Trending down" hides the peak.
- **A problem for every diagnosis.** Only what's active and supported by the data.
- **Problems in chart order.** I order by what's driving the patient. Sometimes that means Goals of Care is problem #1.

**What the societies say.** Under the AMA's CPT E/M revisions (office visits in 2021, inpatient, observation, ED, and the rest of E/M in 2023), visit level is set by medical decision making or total time. History and exam no longer score toward the level; the requirement is a medically appropriate history and/or exam [7]. The billable work lives in the A&P. That's where I'd rather spend words, not on a templated ROS nobody reads.

### The office note: every problem ends with a next step

Outpatient problems are fewer and more focused. Each ends with something concrete: what's ordered, who's referred, when they come back, what they were counseled on. The closing block is a to-do list for the next visit:

```
Follow-up Appt in: 3 months for HFrEF.
Interval Items: TTE, BMP.
Next visit: Review TTE, consider medication adjustment.
```

If the next clinician can't tell what was supposed to happen between visits, the note didn't do its job.

## Shorthand With Limits

Shorthand is the point of this style, but some of it is off-limits. The Joint Commission's official "Do Not Use" list applies to orders and medication-related documentation, including free-text EHR entry [11]:

| Don't write | Write instead |
|---|---|
| U, u | unit |
| IU | International Unit |
| QD, QOD | daily, every other day |
| Trailing zero (5.0 mg) | 5 mg |
| No leading zero (.5 mg) | 0.5 mg |
| MS, MSO4, MgSO4 | morphine sulfate, magnesium sulfate |

ISMP keeps a longer, voluntary list. Two entries that show up in cardiology notes all the time: "cc" (mistaken for "u," use mL) and running the dose into the unit (10mg read as 100 mg, leave a space) [12]. The Joint Commission has also kept ">" and "<" under review for possible addition, because they get read backwards [13].


## Templates & Examples

### Cardiology Consult Note Template

```
Referring: [_], MD
Reason for Consult: [_]
Primary Cardiologist: [To establish at discharge / Dr. _]

[Mr./Ms.] [_] is a [_] y/o [M/F] w/[CAD s/p PCI w/DES to _ (MM/DD/YYYY)], [HFrEF 2/2 ICM/NICM w/LVEF _% on TTE (MM/DD/YYYY)], [HTN, HLD, CKD _] who originally presented to [facility] on [MM/DD/YYYY] w/CC of [_]. [He/She] was transferred to [_] on [MM/DD/YYYY] for [_].

[Pre-presentation events]. [Symptoms leading to presentation/routine HPI information]. [Initial workup and major findings if a transfer]. [Procedures or change in status that prompted transfer].

In the ED, the patient was found to be [_] w/BP [_], HR [_], RR [_], and SpO2 [_] on [_]. EKG on admission showed [_]. Labs were significant for [troponin _/_, BNP _, Cr _]. [Imaging or treatment]. Cardiology was consulted for [_].

TTE (MM/DD/YYYY) LVEF [_]%, [wall motion], [G_DD], [valves], [RV], [effusion]
LHC (MM/DD/YYYY) [anatomy], [intervention]
EKG (MM/DD/YYYY) [rhythm], [rate], [conduction], [ST-T]

Assessment and Plan
1. [Problem]
- [Past: data w/date, Troponin: _ to _ to _ (MM/DD/YYYY)]
- [Present: reasoning]
- [Future: plan w/dose]

2. [Problem]
- [Past]
- [Present]
- [Future]

Thank you for your consult. The cardiology service will [continue to follow / sign off and re-evaluate at your request]. Please call with any questions.
```

### Cardiology Consult Note Example

```
Referring: Roe, MD, Richard
Reason for Consult: NSTEMI
Primary Cardiologist: To establish at discharge

Mr. Doe is a 67 y/o M w/HFrEF w/LVEF 35-40% on TTE (04/18/2025), HTN, HLD, T2DM, and Tobacco Use who originally presented to Example Hospital on 11/09/2026 w/CC of chest pain.

The patient reports 3 days of intermittent substernal chest pressure w/exertion, relieved by rest. On the morning of presentation, he developed chest pressure at rest lasting approximately 45 minutes w/associated diaphoresis and dyspnea. He reports he stopped taking all of his medications approximately 2 months ago.

In the ED, the patient was found to be afebrile w/BP 162/94, HR 98, RR 20, and SpO2 94% on RA. EKG on admission showed NSR 98 w/1-2mm horizontal ST depression in V4-V6, no prior for comparison. Labs were significant for troponin 84/412, BNP 820, Cr 1.3, and K 3.4. CXR showed mild pulmonary vascular congestion. He received ASA 324 mg and was started on heparin gtt. Cardiology was consulted for NSTEMI.

EKG (11/09/2026) NSR 98, 1-2mm horizontal ST depression V4-V6, no prior for comparison.
TTE (04/18/2025) LVEF 35-40%, G1DD, inferior hypokinesis, mild MR, normal RV size and function.

Assessment and Plan
1. NSTEMI
- Troponin: 84 to 412 (11/09/2026).
- EKG w/lateral ST depression, rest angina on day of presentation.
- High-risk features w/dynamic troponin and ST changes, favor early invasive strategy within 24h.
- Received ASA 324 mg, continue ASA 81 mg daily.
- Defer P2Y12 inhibitor loading until coronary anatomy defined given possible need for CABG.
- Continue heparin gtt per ACS nomogram.
- Atorvastatin 80 mg daily.
- Metoprolol succinate 25 mg daily.
- Plan for LHC 11/10/2026, NPO at midnight.
- Check lipid panel and A1c.

2. HFrEF w/LVEF 35-40% on TTE (04/18/2025), AECHF
- BNP: 820 (11/09/2026).
- CXR w/pulmonary vascular congestion, SpO2 94% on RA.
- Mildly volume overloaded i/s/o medication nonadherence and active ischemia.
- Lasix 40 mg IV BID; target UOP >300 mL within 2h of each dose.
- Monitor I/Os, UOP, daily weights, fluid restriction <2L daily.
- Repeat TTE.
- Hold ARNI, SGLT2i, and MRA until post-cath renal function confirmed.

3. Hypokalemia
- K 3.4 on admission.
- Replete to goal K >4, Mg >2 i/s/o ACS and diuresis.

4. Tobacco Use
- Counseled on cessation, offered nicotine replacement.

Thank you for your consult. The cardiology service will continue to follow. Please call with any questions.
```

### Progress Note Template

```
[Mr./Ms.] [_] is a [_] y/o [M/F] w/[PMH] who originally presented to [facility] on [MM/DD/YYYY] w/CC of [_]. LHC (MM/DD/YYYY) w/Dr. [_], [anatomy], [intervention]. TTE (MM/DD/YYYY) LVEF [_]%, [findings].

[No acute events overnight / overnight event]. [Weaned off _ / started _]. [On RA / _L NC]. [NSR _s]. [Cr _ from _]. [UOP _ mL/24h]. [Access site without hematoma]. [Improving / Stable / Worsening].

Assessment and Plan
1. [Problem]
- [Past: today's data]
- [Present: today's decision]
- [Future: plan w/dose]

2. [Problem]
- [Past]
- [Future]
```

### Progress Note Example

```
Ms. Doe is a 72 y/o F w/CAD s/p PCI w/DES to pRCA (06/02/2021), HTN, HLD, and CKD IIIa who originally presented to Example Hospital on 11/08/2026 w/CC of dyspnea. LHC (11/09/2026) w/Dr. Smith, 95% mLCx, DES x1 to mLCx, patent pRCA stent, 40% pLAD, LVEDP 24. TTE (11/10/2026) LVEF 35-40%, G2DD, inferolateral hypokinesis, mild MR, normal RV size and function, no pericardial effusion.

No acute events overnight. Off heparin gtt. On RA. NSR 70s. Cr 1.2 from 1.4. K 4.1 from 3.6. UOP 2,600 mL/24h, net -2.1L. Right radial access site without hematoma. Improving.

Assessment and Plan
1. NSTEMI s/p PCI w/DES to mLCx (11/09/2026).
- Troponin: 64 to 380 to 1,860 to 1,420 (11/09/2026).
- LDL Direct: 148 (11/10/2026), not at goal.
- Culprit mLCx, residual 40% pLAD nonobstructive.
- Continue ASA 81 mg daily and ticagrelor 90 mg BID, DAPT for at least 12 months.
- Continue atorvastatin 80 mg daily, repeat lipid panel in 4 to 12 weeks, add ezetimibe if LDL not <55.
- Cardiac rehab referral at discharge.

2. New HFrEF w/LVEF 35-40% on TTE (11/10/2026), likely ICM
- LVEDP 24 on LHC, net -2.1L, Cr improving.
- Approaching euvolemia.
- Transition to Lasix 40 mg PO daily tomorrow if euvolemic on exam.
- Continue metoprolol succinate 25 mg daily.
- Start sacubitril/valsartan 24/26 mg BID.
- Start empagliflozin 10 mg daily.
- Plan to add spironolactone 12.5 mg daily once K and Cr stable on ARNI.
- Repeat TTE in 3 months on GDMT to reassess LVEF for primary prevention ICD.
- Will need close f/u w/CHF clinic once outpatient.
```

### Office Note: Follow-Up

```
DOS: [MM/DD/YYYY]
PCP: [_]
Reason for Visit: [_] month f/u for [_]
Primary Cardiologist: Dr. [_]
Last Visit: [MM/DD/YYYY] w/Dr. [_]

[Mr./Ms.] [_] is a [_] y/o [M/F] w/[PMH] who presents for [_] month f/u for [_].

Since last visit, [primary interval symptom: character, frequency, triggers, relief]. [Persistent DOE unchanged from baseline]. [Med changes / adherence]. [CPAP compliance, pulm f/u]. [CCS class if angina on the differential]. [He/She] denies chest pain, pressure, or discomfort, syncope, orthopnea, PND, or new lower extremity edema. Overall, [he/she] is without evidence of progression of [his/her] cardiovascular disease or new risk factors by history.

TTE (MM/DD/YYYY) [_]
LHC (MM/DD/YYYY) [_]
CCTA (MM/DD/YYYY) [_]

Assessment and Plan
1. [Problem]
- [Data]
- [Reasoning]
- [Currently on Lasix _ mg daily, will increase to _ mg daily for improved diuresis.]
- [Continue _ and _ for now. Consider medication adjustment pending _.]
- [Provided strict ED precautions. Advised patient to present to the ED for worsening dyspnea, progressive edema, chest pain, or presyncope/syncope.]

2. [Problem]
- [No recent labs. Repeat next visit.]

Follow-up Appt in: [_] months for [_]
Interval Items: [_]
Next visit: [_]
```

### Office Note: New Patient Template

```
DOS: [MM/DD/YYYY]
PCP: [_]
Referring: [_]
Reason for Referral: [_]
Primary Cardiologist: Establishing care w/Dr. [_]

[Mr./Ms.] [_] is a [_] y/o [M/F] w/[PMH] who presents for evaluation of [_].

[Onset, character, triggers, relief, frequency, associated symptoms]. [Pertinent negatives]. [Tobacco _, EtOH _, drugs _]. [He/She] is functionally independent, performing all ADLs and engaging in [_] exercise without limitation. [Premature CAD (1st degree M <55, F <65), SCD, inherited cardiomyopathy; relative and age, or none].

[Prior _ performed _ ago, results not immediately available.]

Assessment and Plan
1. [Problem]
- [Plan]
- F/u in [_] months, will call with [_] results.

Follow-up Appt in: [_] months for [_]
Interval Items: [_]
Next visit: [_]
```

### Office Note: Established Patient Example

```
DOS: 02/12/2027
PCP: Lee, MD, Jack
Reason for Visit: 3 month f/u for CAD and HFrEF.
Primary Cardiologist: Dr. Smith.
Last Visit (if applicable): 11/24/2026 w/Dr. Smith.

Ms. Doe is a 72 y/o F w/CAD s/p PCI w/DES to pRCA (06/02/2021) and DES to mLCx for NSTEMI (11/09/2026), HFrEF 2/2 ICM w/LVEF 35-40% on TTE (11/10/2026), HTN, HLD, and CKD IIIa who presents for 3 month f/u for CAD and HFrEF.

Since last visit, she reports improvement in her DOE and is now walking 20 minutes daily. She is completing phase II cardiac rehab 3 times weekly without limitation. She reports intermittent lightheadedness when standing quickly, occurring a few times per week since sacubitril/valsartan was increased in December, without syncope or falls. Home BP log in the 100s-110s/60s-70s. She reports adherence to all medications, including DAPT, w/o missed doses. Weight stable at home. She denies chest pain, pressure, or discomfort, syncope, orthopnea, PND, or new lower extremity edema. Overall, she is without evidence of progression of her cardiovascular disease or new risk factors by history.

TTE (02/05/2027) LVEF 45-50%, G1DD, mild inferolateral hypokinesis, mild MR, normal RV size and function.
TTE (11/10/2026) LVEF 35-40%, G2DD, inferolateral hypokinesis, mild MR, normal RV size and function, no pericardial effusion.
LHC (11/09/2026) 95% mLCx, DES x1 to mLCx, patent pRCA stent, 40% pLAD, LVEDP 24.

Assessment and Plan
1. CAD s/p PCI w/DES to mLCx for NSTEMI (11/09/2026).
- LDL Direct: 62 (01/28/2027), from 148 (11/10/2026).
- No angina, CCS I, completing cardiac rehab.
- LDL not at goal <55 on max-intensity statin.
- Continue ASA 81 mg daily and ticagrelor 90 mg BID through 11/2027, then reassess for transition to monotherapy.
- Continue atorvastatin 80 mg daily.
- Start ezetimibe 10 mg daily, repeat lipid panel in 6 to 8 weeks.

2. HFimpEF w/LVEF 45-50% on TTE (02/05/2027), previously 35-40% (11/10/2026)
- K 4.6, Cr 1.2 (01/28/2027).
- NYHA I, euvolemic by history, LVEF recovered after revascularization and GDMT
- No indication for primary prevention ICD w/LVEF >35%.
- Continue GDMT despite LVEF improvement; withdrawal associated w/relapse.
- Orthostatic lightheadedness w/home SBP 100s, likely related to ARNI uptitration.
- Decrease sacubitril/valsartan to 24/26 mg BID; prioritize continued beta blocker, SGLT2i, and MRA over ARNI dose.
- Continue metoprolol succinate 50 mg daily, empagliflozin 10 mg daily, spironolactone 12.5 mg daily.
- Currently on Lasix 20 mg daily, euvolemic, will change to Lasix 20 mg daily PRN weight gain >3lb overnight or >5lb in 1 week.
- Counseled on slow positional changes and hydration.
- Repeat BMP in 1 to 2 weeks.

3. HTN
- Home BP 100s-110s/60s-70s.
- At goal, no additional antihypertensives.

Follow-up Appt in: 3 months for CAD and HFimpEF.
Interval Items: BMP in 1 to 2 weeks, lipid panel in 6 to 8 weeks.
Next visit: Review lipids on ezetimibe, reassess orthostatic symptoms on reduced ARNI dose, consider re-uptitration if BP allows, review DAPT duration plan.
```

## References { data-search-exclude }

1. Bozkurt B, Coats AJS, Tsutsui H, et al. [Universal Definition and Classification of Heart Failure][1]. *J Card Fail.* 2021;27(4):387-413.
2. Dehmer GJ, Badhwar V, Bermudez EA, et al. [2020 AHA/ACC Key Data Elements and Definitions for Coronary Revascularization][2]. *Circ Cardiovasc Qual Outcomes.* 2020;13:e000059.
3. Writing Committee. [2022 ACC/AHA Key Data Elements and Definitions for Chest Pain and Acute Myocardial Infarction][3]. *Circ Cardiovasc Qual Outcomes.* 2022;15:e000112.
4. Kuhn T, Basch P, Barr M, Yackel T. [Clinical Documentation in the 21st Century: Executive Summary of a Policy Position Paper From the American College of Physicians][4]. *Ann Intern Med.* 2015;162(4):301-303.
5. Goddu AP, O'Conor KJ, Lanzkron S, et al. [Do Words Matter? Stigmatizing Language and the Transmission of Bias in the Medical Record][5]. *J Gen Intern Med.* 2018;33(5):685-691.
6. Taub CC, Stainback RF, Abraham T, et al. [Guidelines for the Standardization of Adult Echocardiography Reporting: Recommendations From the American Society of Echocardiography][6]. *J Am Soc Echocardiogr.* 2025;38(9).
7. American Medical Association. [CPT Evaluation and Management (E/M) Code and Guideline Changes, 2021-2023][7].
8. Lin CT, McKenzie M, Pell J, Caplan L. [Health Care Provider Satisfaction With a New Electronic Progress Note Format: SOAP vs APSO Format][8]. *JAMA Intern Med.* 2013;173(2):160-162.
9. Sieja A, Pell J, Markley K, et al. [Successful Implementation of APSO Notes Across a Major Health System][9]. *Am J Accountable Care.* 2017;5(1).
10. Weed LL, Weed L. [Medicine in Denial (summarized in "APSO vs SOAP Continued")][10]. CreateSpace; 2011.
11. The Joint Commission. [Facts About the Official "Do Not Use" List][11]. Information Management Standard IM.02.02.01.
12. Institute for Safe Medication Practices. [ISMP List of Error-Prone Abbreviations, Symbols, and Dose Designations][12]. 2024.
13. Clinician.com. [Adding to "Do Not Use" List Requirement Is Dropped][13]. Joint Commission items under annual review, including ">" and "<".

[1]: https://pubmed.ncbi.nlm.nih.gov/33663906/
[2]: https://doi.org/10.1161/HCQ.0000000000000059
[3]: https://doi.org/10.1161/HCQ.0000000000000112
[4]: https://bioethics.pitt.edu/sites/default/files/publication-images/CEPResources/Kuhn%2C%20T%20%282015%29.pdf
[5]: https://doi.org/10.1007/s11606-017-4289-2
[6]: https://doi.org/10.1016/j.echo.2025.06.001
[7]: https://www.ama-assn.org/practice-management/cpt/cpt-evaluation-and-management
[8]: https://pubmed.ncbi.nlm.nih.gov/?term=Lin+CT+SOAP+vs+APSO+format+JAMA+Intern+Med+2013
[9]: https://www.ajmc.com/journals/AJAC/2017/2017-vol5-n1/Successful-Implementation-of-APSO-Notes-Across-a-Major-Health-System
[10]: https://www.healthcareittoday.com/2014/05/20/apso-vs-soap-continued/
[11]: https://jointcommission.org/resources/news-and-multimedia/fact-sheets/facts-about-do-not-use-list
[12]: https://online.ecri.org/hubfs/ISMP/Resources/ISMP_ErrorProneAbbreviation_List.pdf
[13]: https://www.clinician.com/articles/124913-adding-to-8216-do-not-use-8217-list-requirement-is-dropped