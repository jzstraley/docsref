---
title: Atrial Fibrillation
author: J. Austin Straley, DO
date: 2024-03-16
categories:
    - Cardiology
    - Electrophysiology
tags:
    - AF
    - Anticoagulation
---

# Atrial Fibrillation

*Literature reviewed: December 2026*

Framework follows the [2023 ACC/AHA/ACCP/HRS AF Guideline](https://pubmed.ncbi.nlm.nih.gov/38033089/); divergences in the [2024 ESC AF Guideline](https://pubmed.ncbi.nlm.nih.gov/39210723/) are noted where they change practice.

## Classification: AF as a Progressive Disease

The 2023 guideline replaced the purely temporal classification with **stages** that span risk, substrate, and established arrhythmia, so that prevention and risk factor modification are framed as AF therapy rather than an adjunct ([2023 ACC/AHA/ACCP/HRS AF Guideline](https://pubmed.ncbi.nlm.nih.gov/38033089/)).

![AF stages](/assets/images/reference/atrial-fibrillation/af-stages.svg)

- **Stage 1, at risk**: modifiable (obesity, hypertension, alcohol, OSA, inactivity) and nonmodifiable (age, genetics, male sex) risk factors.
- **Stage 2, pre-AF**: structural or electrical atrial substrate without AF.
  - LA enlargement, frequent atrial ectopy, short atrial runs, atrial flutter, device-detected atrial high-rate episodes (AHRE).
- **Stage 3, AF**: the temporal subtypes live here.
  - **3A paroxysmal**: terminates spontaneously or with intervention within 7 days.
  - **3B persistent**: continuous >7 days, requires intervention.
  - **3C long-standing persistent**: continuous >12 months.
  - **3D successful ablation**: freedom from AF after ablation or surgical intervention.
- **Stage 4, permanent**: shared decision to stop pursuing sinus rhythm.
  - "Permanent" is a treatment decision, not a biological property; revisiting rhythm control is legitimate if symptoms or LV function change.

**Mechanism of progression.** Pulmonary vein triggers initiate paroxysmal AF; with time, atrial stretch, fibrosis, and electrical remodeling (shortened refractoriness from L-type Ca²⁺ current downregulation) create a substrate that sustains reentry independent of triggers. This is why PVI alone works best early and why early rhythm control and risk factor modification are the two levers that slow progression.

## Stroke Risk

- AF carries a **near 5-fold excess stroke risk**, independent of other cardiovascular conditions ([Framingham, 1991](https://pubmed.ncbi.nlm.nih.gov/1866765/)).
  - Prospective cohort (n = 5,070; 34-year follow-up).
  - Attributable risk rises with age: 1.5% at 50-59 years to **23.5% at 80-89 years**; at 80-89, AF was the only cardiovascular condition with an independent effect on stroke.
- Mechanism: loss of organized atrial contraction plus LA appendage (LAA) morphology produces stasis; endothelial dysfunction and a hypercoagulable milieu complete Virchow's triad. Most nonvalvular AF thrombi form in the LAA, the rationale for LAAO.

### CHA2DS2-VASc

| Letter | Risk factor | Points |
|---|---|---|
| C | Congestive HF or LV dysfunction | 1 |
| H | Hypertension | 1 |
| A2 | Age ≥75 years | 2 |
| D | Diabetes mellitus | 1 |
| S2 | Prior stroke, TIA, or thromboembolism | 2 |
| V | Vascular disease (prior MI, PAD, aortic plaque) | 1 |
| A | Age 65-74 years | 1 |
| Sc | Sex category (female) | 1 |
| | **Maximum score** | **9** |

| Score (men) | Score (women) | Annual TE risk | 2023 ACC/AHA/ACCP/HRS |
|---|---|---|---|
| 0 | 1 | <1% | No antithrombotic therapy |
| 1 | 2 | 1 to <2% | OAC reasonable (COR 2a) |
| ≥2 | ≥3 | ≥2% | OAC recommended (COR 1) |

- Derived in the Euro Heart Survey (n = 1,084) to refine CHADS2, which placed 61.9% of patients in an ambiguous intermediate stratum ([CHA2DS2-VASc, 2010](https://pubmed.ncbi.nlm.nih.gov/19762550/)).
  - Modest discrimination (C statistic about 0.6); its main value is identifying the **truly low risk** (no TE events in the low-risk group vs 1.4% in CHADS2 low risk).
- **2023 ACC/AHA**: anticoagulate when estimated annual thromboembolic risk is **≥2%** (COR 1), reasonable at **1-<2%** (COR 2a), not indicated below that ([2023 ACC/AHA/ACCP/HRS AF Guideline](https://pubmed.ncbi.nlm.nih.gov/38033089/)).
  - Operationally, ≥2% corresponds to CHA2DS2-VASc **≥2 in men or ≥3 in women**; 1 to 2% to a score of 1 in men or 2 in women.
  - The guideline explicitly allows other validated scores (ATRIA, GARFIELD-AF) and nonscore risk modifiers (AF burden, LA size, CKD, obesity) when the decision is borderline.
- **2024 ESC**: drops sex and uses **CHA2DS2-VA**; OAC recommended at ≥2, considered at 1 ([2024 ESC AF Guideline](https://pubmed.ncbi.nlm.nih.gov/39210723/)). Female sex is a risk modifier that requires other risk factors to manifest, so removing it simplifies decisions without changing who gets treated.

### Bleeding Risk

- HAS-BLED (n = 3,978, Euro Heart Survey): C statistic 0.72 for 1-year major bleeding ([HAS-BLED, 2010](https://pubmed.ncbi.nlm.nih.gov/20299623/)).
- Use bleeding scores to **find and fix modifiable risk** (uncontrolled BP, labile INR, concomitant antiplatelets or NSAIDs, alcohol), **not to withhold OAC**. Most HAS-BLED components are also stroke risk factors, so high HAS-BLED usually means high net benefit from OAC.

### Subclinical and Device-Detected AF

The stroke risk of AHRE is lower than for clinical AF, and the absolute benefit of OAC shrinks accordingly.

- [ARTESIA (2024)](https://pubmed.ncbi.nlm.nih.gov/37952132/)
  - Double-blind RCT (n = 4,012); device-detected AF 6 minutes to 24 hours; mean age 76.8, mean CHA2DS2-VASc 3.9.
  - Apixaban vs aspirin 81 mg, mean follow-up 3.5 years:
    - Stroke or SE: **0.78% vs 1.24%/year** (HR 0.63; 95% CI 0.45-0.88).
    - Major bleeding: 1.71% vs 0.94%/year (HR 1.80; 95% CI 1.26-2.57).
- [NOAH-AFNET 6 (2023)](https://pubmed.ncbi.nlm.nih.gov/37622677/)
  - Double-blind RCT (n = 2,536); AHRE ≥6 minutes, age ≥65 plus 1 risk factor; median AHRE duration 2.8 hours.
  - Edoxaban vs placebo, stopped early at median 21 months:
    - CV death, stroke, or SE: 3.2% vs 4.0%/year (HR 0.81; 95% CI 0.60-1.08; p = 0.15); **stroke about 1%/year in both arms**.
    - Death or major bleeding: 5.9% vs 4.5%/year (HR 1.31; 95% CI 1.02-1.67).
    - ECG-documented AF developed in 18.2% (8.7%/year), so serial rhythm surveillance matters more than the initial decision.
- Synthesis: the two trials agree that OAC reduces stroke about one third at the cost of more bleeding; the net trade-off depends on absolute stroke risk. The 2023 guideline supports OAC for AHRE ≥24 hours with elevated risk (2a) and individualized decisions for shorter episodes in higher-risk patients (2b).

## Anticoagulation

### DOAC vs Warfarin

- **[DOACs](/reference/pharmacology/hematology-inflammation/antithrombotics/#b-factor-xa-inhibitors) are preferred over warfarin** (COR 1) except in moderate to severe mitral stenosis or a [mechanical valve](/reference/cardiology/valvular-structural/prosthetic-valves/#doacs-are-contraindicated) ([2023 ACC/AHA/ACCP/HRS AF Guideline](https://pubmed.ncbi.nlm.nih.gov/38033089/)).
- **Aspirin alone, or aspirin plus clopidogrel, is not an alternative** for stroke prevention in AF; bleeding risk approaches OAC with much less efficacy.
- Pooled phase 3 trials (n = 71,683) ([24315724](https://pubmed.ncbi.nlm.nih.gov/24315724/)):
  - Stroke or SE: RR **0.81** (95% CI 0.73-0.91), driven by hemorrhagic stroke (RR 0.49).
  - Intracranial hemorrhage: RR **0.48** (95% CI 0.39-0.59).
  - All-cause mortality: RR 0.90 (95% CI 0.85-0.95).
  - GI bleeding: RR **1.25** (95% CI 1.01-1.55).
  - Larger relative reduction in major bleeding when center TTR was <66% (RR 0.69 vs 0.93; p interaction 0.022).
- **Mechanism of the ICH advantage**: warfarin depletes factor VII, which complexes with tissue factor that is abundant in the brain; direct thrombin and Xa inhibition leave the TF:VIIa initiation pathway intact.

| Trial | Agent and dose | n | Stroke or SE (DOAC vs warfarin, %/year) | Major bleeding (%/year) | Key point |
|---|---|---|---|---|---|
| [RE-LY (2009)](https://pubmed.ncbi.nlm.nih.gov/19717844/) | Dabigatran 150 mg BID | 18,113 | **1.11 vs 1.69** (RR 0.66) | 3.11 vs 3.36 (NS) | 150 mg superior for stroke or SE; 110 mg noninferior with less bleeding (2.71%/year); both reduced hemorrhagic stroke |
| [ROCKET AF (2011)](https://pubmed.ncbi.nlm.nih.gov/21830957/) | Rivaroxaban 20 mg daily | 14,264 | 1.7 vs 2.2 (HR 0.79, per protocol) | Major plus CRNM 14.9 vs 14.5 | Superiority not shown in ITT (HR 0.88); less ICH (0.5 vs 0.7%) and fatal bleeding |
| [ARISTOTLE (2011)](https://pubmed.ncbi.nlm.nih.gov/21870978/) | Apixaban 5 mg BID | 18,201 | **1.27 vs 1.60** (HR 0.79) | **2.13 vs 3.09** (HR 0.69) | Superior for efficacy, bleeding, and mortality (HR 0.89) |
| [ENGAGE AF (2013)](https://pubmed.ncbi.nlm.nih.gov/24251359/) | Edoxaban 60 mg daily | 21,105 | 1.18 vs 1.50 (HR 0.79, on treatment) | 2.75 vs 3.43 (HR 0.80) | Lower CV death (HR 0.86); 30 mg regimen not used for AF |

### DOAC Dosing

Dose reductions apply only to the label criteria; off-label underdosing is common and associated with stroke without a bleeding benefit.

| Agent | Standard dose | Reduced dose and criteria | Avoid |
|---|---|---|---|
| Apixaban | 5 mg BID | **2.5 mg BID** if ≥2 of: age ≥80, weight ≤60 kg, Cr ≥1.5 mg/dL | Strong dual CYP3A4/P-gp inhibitors (reduce or avoid) |
| Rivaroxaban | 20 mg daily with evening meal | 15 mg daily if CrCl 15-50 mL/min | CrCl <15 |
| Dabigatran | 150 mg BID | 75 mg BID if CrCl 15-30 (US label) | CrCl <15; P-gp inhibitors with CrCl <50 |
| Edoxaban | 60 mg daily | 30 mg daily if CrCl 15-50, weight ≤60 kg, or certain P-gp inhibitors | **CrCl >95** (reduced efficacy vs warfarin) |

### Special Situations

- **Frail elderly on stable warfarin**: do not reflexively switch.
  - [FRAIL-AF (2023)](https://pubmed.ncbi.nlm.nih.gov/37634130/): pragmatic open-label RCT (n = 1,330; mean age 83; Groningen Frailty Indicator ≥3). Switching to a DOAC increased major or CRNM bleeding (HR **1.69**; 95% CI 1.23-2.32) without reducing thromboembolism (HR 1.26; 95% CI 0.60-2.61); stopped for futility.
- **AF with ACS or PCI**: DOAC plus P2Y12 inhibitor, dropping aspirin early.
  - [AUGUSTUS (2019)](https://pubmed.ncbi.nlm.nih.gov/30883055/): 2×2 factorial RCT (n = 4,614).
    - Apixaban vs VKA: major or CRNM bleeding 10.5% vs 14.7% (HR 0.69); death or hospitalization 23.5% vs 27.4% (HR 0.83).
    - Aspirin vs placebo: bleeding 16.1% vs 9.0% (HR 1.89) with similar ischemic events.
- **Periprocedural interruption**: bridging is not needed for most patients on warfarin.
  - [BRIDGE (2015)](https://pubmed.ncbi.nlm.nih.gov/26095867/): double-blind RCT (n = 1,884). Arterial thromboembolism 0.4% (no bridge) vs 0.3% (bridge; noninferior); major bleeding **1.3% vs 3.2%** (RR 0.41).
  - DOACs need no bridging by pharmacokinetics; hold interval depends on agent, CrCl, and procedural bleeding risk.

## Rate vs Rhythm Control

### Historical Rate vs Rhythm Equipoise

- [AFFIRM (2002)](https://pubmed.ncbi.nlm.nih.gov/12466506/)
  - RCT (n = 4,060; mean age 69.7; high stroke or death risk).
  - Rhythm (mostly amiodarone, sotalol) vs rate control, 5-year mortality: 23.8% vs 21.3% (HR 1.15; 95% CI 0.99-1.34; p = 0.08).
  - More hospitalizations and drug adverse effects with rhythm control; most strokes occurred off warfarin or with subtherapeutic INR.
  - Limitation: older AADs with substantial toxicity, older population, and frequent OAC discontinuation after "successful" rhythm control. AFFIRM tested a drug strategy, not sinus rhythm itself.

### Early Rhythm Control

- [EAST-AFNET 4 (2020)](https://pubmed.ncbi.nlm.nih.gov/32865375/)
  - Open RCT (n = 2,789); AF diagnosed **≤1 year** (median 36 days) with cardiovascular conditions.
  - Early rhythm control (AAD or ablation) vs usual care, median 5.1 years:
    - CV death, stroke, HF or ACS hospitalization: **3.9 vs 5.0 per 100 person-years** (HR 0.79; 96% CI 0.66-0.94).
    - Serious rhythm-control adverse events 4.9% vs 1.4%.
  - Most early rhythm control was delivered with [antiarrhythmic drugs](/reference/pharmacology/cardiovascular/antiarrhythmics/) rather than ablation; the distinguishing variable was timing, before substrate is established.
- The 2023 guideline now favors rhythm control early in the course (within 1 year of diagnosis) to reduce hospitalizations, stroke, and mortality, not only for symptoms.

### Rate Control

- [RACE II (2010)](https://pubmed.ncbi.nlm.nih.gov/20231232/)
  - RCT (n = 614); **permanent AF**.
  - Lenient (resting HR <110) vs strict (<80 at rest, <110 with moderate exercise), 3 years:
    - Composite CV death, HF hospitalization, stroke, SE, bleeding, life-threatening arrhythmia: 12.9% vs 14.9% (noninferior).
    - Target achieved 97.7% vs 67.0% with fewer visits.
  - Caveat: few patients had reduced LVEF; in HFrEF or tachycardia-mediated cardiomyopathy, tighter control remains reasonable.
- Agent selection:
  - **β-blockers**: first line with HFrEF, CAD, or high adrenergic tone.
  - **Diltiazem or verapamil**: IV nondihydropyridine CCB is harmful in moderate or severe LV systolic dysfunction (COR 3: Harm; negative inotropy); acute IV rate control with these agents presumes LVEF >40%.
  - **Digoxin**: vagally mediated AV nodal slowing; ineffective with exertion or high sympathetic tone, so best as an add-on or in sedentary or hypotensive patients.
    - [RATE-AF (2020)](https://pubmed.ncbi.nlm.nih.gov/33351042/): open RCT (n = 160; age ≥60; permanent AF, NYHA ≥II). Low-dose digoxin vs bisoprolol: no difference in 6-month SF-36 physical score or resting HR (76.9 vs 74.8 bpm); 2-class EHRA improvement **53% vs 9%** (aOR 10.3).
  - **AV node ablation plus pacing** (conduction system pacing increasingly preferred) when drugs fail.

### Antiarrhythmic Drugs

| Agent | Class | Use when | Avoid or key toxicity |
|---|---|---|---|
| Flecainide, propafenone | IC | Structurally normal heart; "pill in the pocket" | **CAD, prior MI, LVH with scar, HFrEF** (CAST proarrhythmia); co-prescribe AV nodal blocker to prevent 1:1 flutter |
| Dronedarone | III (multichannel) | Paroxysmal or persistent AF without advanced HF | NYHA IV or recent decompensation; **permanent AF**; hepatotoxicity |
| Sotalol | III (plus β-blockade) | CAD with preserved LVEF | QT prolongation, renal dosing, in-hospital initiation |
| Dofetilide | III | HFrEF or CAD | Mandatory **3-day inpatient** QT monitoring; CrCl-based dosing |
| Amiodarone | III (multichannel) | HFrEF; most effective drug | Thyroid, pulmonary, hepatic, ocular, skin toxicity; use the lowest dose for the shortest time |

- [ATHENA (2009)](https://pubmed.ncbi.nlm.nih.gov/19213680/)
  - Double-blind RCT (n = 4,628); paroxysmal or persistent AF with risk factors.
  - Dronedarone 400 mg BID vs placebo, mean 21 months:
    - CV hospitalization or death: 31.9% vs 39.4% (HR **0.76**; 95% CI 0.69-0.84).
    - CV death 2.7% vs 3.9% (HR 0.71), largely arrhythmic death.
    - All-cause death HR 0.84 (95% CI 0.66-1.08; NS).

![Rhythm control algorithm](/assets/images/reference/atrial-fibrillation/af-rhythm-control.svg)

### Cardioversion

- AF ≥48 hours or unknown duration: **≥3 weeks of therapeutic OAC or TEE** (or CT) to exclude LAA thrombus before [cardioversion](/reference/cardiology/electrophysiology/cardioversion/), then **≥4 weeks** of OAC afterward regardless of CHA2DS2-VASc.
  - Post-cardioversion atrial stunning (mechanical recovery lags electrical recovery) is why thromboembolic risk peaks in the first weeks after successful cardioversion.
- Long-term OAC after cardioversion follows the stroke risk profile, not the rhythm.

## Catheter Ablation

- Pulmonary vein isolation (PVI) is the cornerstone; additional lesion sets (posterior wall, linear) have not consistently improved outcomes in persistent AF.

### First-Line Ablation

- [EARLY-AF (2021)](https://pubmed.ncbi.nlm.nih.gov/33197159/)
  - RCT (n = 303); symptomatic paroxysmal AF, **treatment naive**; all patients had implantable loop recorders.
  - Cryoballoon ablation vs AAD, 1 year:
    - Any atrial tachyarrhythmia recurrence: **42.9% vs 67.8%** (HR 0.48; 95% CI 0.35-0.66).
    - Symptomatic recurrence: 11.0% vs 26.2%.
    - Serious adverse events 3.2% vs 4.0%.
- The 2023 guideline gives **COR 1** to ablation as first-line therapy in selected (generally younger, few comorbidities) patients with symptomatic paroxysmal AF.

### Ablation and Hard Outcomes

- [CABANA (2019)](https://pubmed.ncbi.nlm.nih.gov/30874766/)
  - Open RCT (n = 2,204; age ≥65 or <65 with ≥1 stroke risk factor; 57.1% persistent AF).
  - Ablation vs drug therapy, median 48.5 months, ITT:
    - Death, disabling stroke, serious bleeding, cardiac arrest: 8.0% vs 9.2% (HR 0.86; 95% CI 0.65-1.15; p = 0.30).
    - All-cause mortality 5.2% vs 6.1% (HR 0.85; NS).
  - Limitation: **27.5% crossover** from drug to ablation and 9.2% of the ablation arm not ablated bias ITT toward the null; per-treatment analyses favored ablation but are hypothesis generating. Ablation is primarily for symptoms and AF burden in this population.

### Ablation in Heart Failure

- [CASTLE-AF (2018)](https://pubmed.ncbi.nlm.nih.gov/29385358/)
  - RCT (n = 363); NYHA II-IV, **LVEF ≤35%**, ICD in place; AAD failure or intolerance.
  - Ablation vs medical therapy, median 37.8 months:
    - Death or HF hospitalization: **28.5% vs 44.6%** (HR 0.62; 95% CI 0.43-0.87).
    - All-cause death: 13.4% vs 25.0% (HR 0.53; 95% CI 0.32-0.86).
  - Limitation: highly selected population with ICDs, open label, industry funded.
- [CASTLE-HTx (2023)](https://pubmed.ncbi.nlm.nih.gov/37634135/)
  - Single-center open RCT (n = 194); **end-stage HF** referred for transplant evaluation.
  - Ablation plus GDMT vs GDMT alone, median 18 months:
    - Death, LVAD, or urgent transplant: **8% vs 30%** (HR 0.24; 95% CI 0.11-0.52).
    - All-cause death: 6% vs 20% (HR 0.29).
- Mechanism: AF in HFrEF worsens LV function through loss of atrial kick, rapid and irregular ventricular filling, and tachycardia; irregularity alone reduces cardiac output even at controlled rates, which is why rhythm control helps beyond rate control.
- The 2023 guideline gives **COR 1** to catheter ablation in appropriate patients with AF and HFrEF.

### Energy Source

- [ADVENT (2023)](https://pubmed.ncbi.nlm.nih.gov/37634148/)
  - Single-blind noninferiority RCT (n = 607); drug-refractory paroxysmal AF.
  - Pulsed field ablation vs thermal (RF or cryoballoon), 1 year:
    - Freedom from composite failure: 73.3% vs 71.3% (noninferior).
    - Serious adverse events: 2.1% vs 1.5% (noninferior).
  - PFA selectively electroporates myocardium (lower irreversible electroporation threshold than esophagus or phrenic nerve), the basis for its tissue-selectivity safety rationale; efficacy equals but does not exceed thermal energy.

### Risk Factor Modification

Substrate is modifiable; risk factor modification improves ablation and drug outcomes.

- Weight loss: guideline **COR 1** for overweight or obese patients with a target of **≥10% loss**.
  - [LEGACY (2015)](https://pubmed.ncbi.nlm.nih.gov/25792361/): observational cohort (n = 355; BMI ≥27). Weight loss ≥10% associated with **6-fold greater probability of arrhythmia-free survival** (95% CI 3.4-10.3) vs <10%; weight fluctuation >5% doubled recurrence risk.
- Alcohol:
  - [Alcohol abstinence RCT (2020)](https://pubmed.ncbi.nlm.nih.gov/31893513/): open RCT (n = 140; ≥10 drinks/week). Abstinence vs usual intake over 6 months: recurrence **53% vs 73%** (HR 0.55; 95% CI 0.36-0.84); AF burden 0.5% vs 1.2%.
- Also: BP control, OSA treatment, physical activity, glycemic control, smoking cessation.

## Left Atrial Appendage Occlusion

![Stroke prevention algorithm](/assets/images/reference/atrial-fibrillation/af-stroke-prevention.svg)

### Surgical LAAO

- [LAAOS III (2021)](https://pubmed.ncbi.nlm.nih.gov/33999547/)
  - RCT (n = 4,770 analyzed); AF with CHA2DS2-VASc ≥2 undergoing cardiac surgery for another indication; mean CHA2DS2-VASc 4.2.
  - Concomitant LAAO vs none, mean 3.8 years (77% remained on OAC at 3 years):
    - Ischemic stroke or SE: **4.8% vs 7.0%** (HR 0.67; 95% CI 0.53-0.85).
  - LAAO is **additive to, not a replacement for**, OAC in this population.

### Percutaneous LAAO

- [PROTECT AF and PREVAIL 5-year (2017)](https://pubmed.ncbi.nlm.nih.gov/29103847/)
  - Patient-level meta-analysis (n = 1,114; 4,343 patient-years); Watchman vs warfarin (2:1).
  - Composite stroke, SE, CV or unexplained death: HR 0.82 (p = 0.27).
  - **Ischemic stroke or SE numerically higher with LAAO** (HR 1.71; p = 0.080), offset by less hemorrhagic stroke (HR 0.20), disabling or fatal stroke (HR 0.45), and all-cause death (HR 0.73).
- [OPTION (2025)](https://pubmed.ncbi.nlm.nih.gov/39555822/)
  - RCT (n = 1,600); after catheter ablation, CHA2DS2-VASc ≥2 (men) or ≥3 (women).
  - LAAO vs OAC (mostly DOAC), 36 months:
    - Non-procedural major or CRNM bleeding: **8.5% vs 18.1%** (superior).
    - Death, stroke, or SE: 5.3% vs 5.8% (noninferior).
- [CHAMPION-AF (2026)](https://pubmed.ncbi.nlm.nih.gov/41910347/)
  - RCT (n = 3,000); **OAC-eligible** patients; mean CHA2DS2-VASc 3.5.
  - Watchman FLX vs DOAC, 3 years:
    - CV death, stroke, or SE: 5.7% vs 4.8% (difference 0.9 percentage points; 95% CI -0.8 to 2.6; noninferior at a 4.8-point margin).
    - Non-procedural bleeding: **10.9% vs 19.0%** (HR 0.55; 95% CI 0.45-0.67).
  - Caveat: the noninferiority margin is wide relative to the event rate, and the point estimate for efficacy favors DOAC; ischemic stroke specifically, not the composite, is the endpoint to scrutinize before extending LAAO to OAC-eligible patients broadly.
- Current guideline position (2023): percutaneous LAAO is **COR 2a** when long-term OAC is contraindicated for a nonreversible cause, and **2b** for high bleeding risk based on patient preference. OPTION and CHAMPION-AF postdate the guideline and may expand indications.
- Post-implant antithrombotic regimens vary by device and trial; device-related thrombus and peridevice leak are the main device-specific failure modes and are the reason for post-implant TEE or CT surveillance.

## Other Resources

- [2023 ACC Guideline for the Diagnosis and Management of Atrial Fibrillation](https://www.jacc.org/doi/10.1016/j.jacc.2023.08.017?_ga=2.45022564.1154516009.1714005509-1652560432.1713342738)
- [StatPearls](https://www.ncbi.nlm.nih.gov/books/NBK526072/)
- [EMCrit Afib/Aflutter](https://emcrit.org/ibcc/af/)
- Arrhythmia Databases
    - [Physionet](https://physionet.org/content/mitdb/1.0.0/)
    - [Physionet Database](https://archive.physionet.org/physiobank/database/html/mitdbdir/mitdbdir.htm)

## References

1. Joglar JA, et al. [2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation](https://pubmed.ncbi.nlm.nih.gov/38033089/). Circulation. 2024.
2. Van Gelder IC, et al. [2024 ESC Guidelines for the management of atrial fibrillation](https://pubmed.ncbi.nlm.nih.gov/39210723/). Eur Heart J. 2024.
3. Wolf PA, et al. [Atrial fibrillation as an independent risk factor for stroke: the Framingham Study](https://pubmed.ncbi.nlm.nih.gov/1866765/). Stroke. 1991.
4. Lip GY, et al. [CHA2DS2-VASc derivation, Euro Heart Survey](https://pubmed.ncbi.nlm.nih.gov/19762550/). Chest. 2010.
5. Pisters R, et al. [HAS-BLED, Euro Heart Survey](https://pubmed.ncbi.nlm.nih.gov/20299623/). Chest. 2010.
6. Healey JS, et al. [ARTESIA](https://pubmed.ncbi.nlm.nih.gov/37952132/). N Engl J Med. 2024.
7. Kirchhof P, et al. [NOAH-AFNET 6](https://pubmed.ncbi.nlm.nih.gov/37622677/). N Engl J Med. 2023.
8. Ruff CT, et al. [DOAC vs warfarin meta-analysis](https://pubmed.ncbi.nlm.nih.gov/24315724/). Lancet. 2014.
9. Connolly SJ, et al. [RE-LY](https://pubmed.ncbi.nlm.nih.gov/19717844/). N Engl J Med. 2009.
10. Patel MR, et al. [ROCKET AF](https://pubmed.ncbi.nlm.nih.gov/21830957/). N Engl J Med. 2011.
11. Granger CB, et al. [ARISTOTLE](https://pubmed.ncbi.nlm.nih.gov/21870978/). N Engl J Med. 2011.
12. Giugliano RP, et al. [ENGAGE AF-TIMI 48](https://pubmed.ncbi.nlm.nih.gov/24251359/). N Engl J Med. 2013.
13. Joosten LPT, et al. [FRAIL-AF](https://pubmed.ncbi.nlm.nih.gov/37634130/). Circulation. 2024.
14. Lopes RD, et al. [AUGUSTUS](https://pubmed.ncbi.nlm.nih.gov/30883055/). N Engl J Med. 2019.
15. Douketis JD, et al. [BRIDGE](https://pubmed.ncbi.nlm.nih.gov/26095867/). N Engl J Med. 2015.
16. Wyse DG, et al. [AFFIRM](https://pubmed.ncbi.nlm.nih.gov/12466506/). N Engl J Med. 2002.
17. Kirchhof P, et al. [EAST-AFNET 4](https://pubmed.ncbi.nlm.nih.gov/32865375/). N Engl J Med. 2020.
18. Van Gelder IC, et al. [RACE II](https://pubmed.ncbi.nlm.nih.gov/20231232/). N Engl J Med. 2010.
19. Kotecha D, et al. [RATE-AF](https://pubmed.ncbi.nlm.nih.gov/33351042/). JAMA. 2020.
20. Hohnloser SH, et al. [ATHENA](https://pubmed.ncbi.nlm.nih.gov/19213680/). N Engl J Med. 2009.
21. Andrade JG, et al. [EARLY-AF](https://pubmed.ncbi.nlm.nih.gov/33197159/). N Engl J Med. 2021.
22. Packer DL, et al. [CABANA](https://pubmed.ncbi.nlm.nih.gov/30874766/). JAMA. 2019.
23. Marrouche NF, et al. [CASTLE-AF](https://pubmed.ncbi.nlm.nih.gov/29385358/). N Engl J Med. 2018.
24. Sohns C, et al. [CASTLE-HTx](https://pubmed.ncbi.nlm.nih.gov/37634135/). N Engl J Med. 2023.
25. Reddy VY, et al. [ADVENT](https://pubmed.ncbi.nlm.nih.gov/37634148/). N Engl J Med. 2023.
26. Pathak RK, et al. [LEGACY](https://pubmed.ncbi.nlm.nih.gov/25792361/). J Am Coll Cardiol. 2015.
27. Voskoboinik A, et al. [Alcohol abstinence in drinkers with AF](https://pubmed.ncbi.nlm.nih.gov/31893513/). N Engl J Med. 2020.
28. Whitlock RP, et al. [LAAOS III](https://pubmed.ncbi.nlm.nih.gov/33999547/). N Engl J Med. 2021.
29. Reddy VY, et al. [PREVAIL and PROTECT AF 5-year outcomes](https://pubmed.ncbi.nlm.nih.gov/29103847/). J Am Coll Cardiol. 2017.
30. Wazni OM, et al. [OPTION](https://pubmed.ncbi.nlm.nih.gov/39555822/). N Engl J Med. 2025.
31. Doshi SK, et al. [CHAMPION-AF](https://pubmed.ncbi.nlm.nih.gov/41910347/). N Engl J Med. 2026.
