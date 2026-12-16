---
title: ACS
author: J. Austin Straley, DO
date: 2022-11-24
categories:
    - Cardiology
tags:
    - Chest Pain
    - ACS
---

# Acute Coronary Syndromes

*Literature reviewed: December 2026*

Covers STEMI and NSTE-ACS (NSTEMI and unstable angina) from first medical contact through secondary prevention. Framework: [2025 ACC/AHA/ACEP/NAEMSP/SCAI ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/), which incorporates evidence published since the 2013 STEMI and 2014 NSTE-ACS guidelines and, with the 2021 revascularization guideline, retires and replaces the 2016 DAPT focused update. Its literature search ran July 2023 to April 2024, so several trials discussed below (REBOOT, BETAMI-DANBLOCK, CLEAR) postdate it.

## Definitions and Pathophysiology

- **Myocardial infarction** = acute myocardial injury (rise and/or fall of cTn with at least one value above the 99th percentile URL) plus clinical evidence of ischemia ([Fourth Universal Definition of MI (2018)](https://pubmed.ncbi.nlm.nih.gov/30153967/)).
  - Injury without ischemic evidence is **myocardial injury**, not MI (sepsis, myocarditis, PE, CKD).
  - **Type 1**: atherothrombotic event (plaque rupture or erosion with intraluminal thrombus). The guideline's recommendations address type 1 MI.
  - **Type 2**: supply and demand mismatch without acute atherothrombosis (tachyarrhythmia, hypotension, anemia, hypoxemia, vasospasm, SCAD in the UDMI framework). Treat the trigger; ACS antithrombotic pathways do not apply.
  - Types 3 to 5: sudden death before biomarkers, PCI-related, CABG-related.
- **Unstable angina**: ischemic symptoms without cTn rise; increasingly rare as hs-cTn assays detect smaller injury.
- **Why STEMI and NSTE-ACS differ mechanistically**
  - Occlusive thrombus with absent collateral flow produces transmural ischemia; the injury current points toward the epicardium and produces ST elevation in leads facing the territory.
  - Non-occlusive thrombus, distal embolization, or occlusion with collateral support produces subendocardial ischemia: ST depression, T inversion, or a normal ECG.
  - The ECG classification is a surrogate for coronary occlusion and is imperfect in both directions. Posterior (circumflex) occlusion often shows only V1-V3 ST depression; LBBB and paced rhythms obscure ST analysis. These are the main "STEMI equivalents" that warrant the reperfusion pathway despite failing millimeter criteria.
- **ECG criteria for STEMI** (new ST elevation at the J point in 2 contiguous leads, absent LVH or LBBB) ([30153967](https://pubmed.ncbi.nlm.nih.gov/30153967/)):
  - V2-V3: ≥2 mm in men ≥40 y; ≥2.5 mm in men <40 y; ≥1.5 mm in women.
  - All other leads: ≥1 mm.

## Initial Evaluation

![Initial management algorithm for suspected ACS](/assets/images/reference/acs/acs-initial-management-algorithm.svg)

### ECG

- **12-lead ECG acquired and interpreted within 10 minutes** of first medical contact, prehospital or in the ED (COR 1, LOE B-NR) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - Nondiagnostic initial ECG with ongoing suspicion: serial ECGs (COR 1; LOE C-LD prehospital, B-NR in hospital).
  - EMS advance notification of the receiving PCI center (COR 1, LOE B-NR).

### Troponin

- **cTn as soon as possible, preferably hs-cTn** (COR 1, LOE B-NR); repeat at **1-2 h for hs-cTn** and 3-6 h for conventional assays (COR 1, LOE B-NR) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- Rapid algorithms trade sensitivity against the fraction ruled out; the tradeoff is assay specific.
  - Prospective multicenter diagnostic study (n = 4,663; NSTEMI type 1 prevalence 14.2%), centrally adjudicated ([41706062](https://pubmed.ncbi.nlm.nih.gov/41706062/)):
    - hs-cTnI Architect: ESC 0/1 h sensitivity 100% (95% CI 99.4-100) vs High-STEACS 0/2 h 98.1% (96.7-99), but rule-out fraction 52% vs 72.5%.
    - Differences smaller with hs-cTnI Centaur/Atellica and absent with hs-cTnT Elecsys; specificity consistently higher with ESC 0/1 h.

### Initial Medical Therapy

- **Oxygen only for SpO2 <90%** (COR 1, LOE C-LD); routine oxygen at SpO2 ≥90% not recommended (COR 3: No Benefit, LOE A) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - [DETO2X-AMI (2017)](https://pubmed.ncbi.nlm.nih.gov/28844200/)
    - Registry-based RCT (n = 6,629); suspected MI, SpO2 ≥90%.
    - Oxygen 6 L/min for 6-12 h vs ambient air: 1-year death 5.0% vs 5.1% (HR 0.97; 95% CI 0.79-1.21). Peak troponin no different.
- **Aspirin**: oral load then daily low dose to reduce death and MACE (COR 1, LOE A); load 162-325 mg, maintenance 75-100 mg ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Nitroglycerin**: SL only with SBP ≥90 mm Hg; avoid IV nitroglycerin with suspected RV infarction, SBP <90 mm Hg, or SBP >30 mm Hg below baseline ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - Mechanism of harm in RV infarction: preload-dependent RV output collapses with venodilation.
- **Morphine**: IV 2-4 mg, repeat every 5-15 min as needed; **delays absorption and effect of oral P2Y12 inhibitors** (opioid-induced gastroparesis) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Nonaspirin NSAIDs**: avoid for ischemic pain; associated with increased MACE ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).

### Risk Stratification

- **GRACE** is superior to subjective physician assessment and is the score most tied to invasive timing ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - Derivation: 11,389 ACS patients across the STEMI and NSTE spectrum ([GRACE (2003)](https://pubmed.ncbi.nlm.nih.gov/14581255/)).
    - 8 variables carry 89.9% of prognostic information: age (OR 1.7/10 y), Killip class (2.0/class), SBP (1.4/20 mm Hg decrease), ST deviation (2.4), cardiac arrest at presentation (4.3), creatinine (1.2/1 mg/dL), positive initial cardiac enzymes (1.6), heart rate (1.3/30 bpm).
    - In-hospital mortality c statistic 0.83 (derivation), 0.84 (GRACE validation), 0.79 (GUSTO IIb).
  - **GRACE >140** is the conventional high-risk threshold for early invasive timing (see VERDICT below).
- TIMI scores: TIMI NSTE-ACS predicts 14-day death, MI, or urgent revascularization; TIMI STEMI predicts 30-day death ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).

## STEMI: Reperfusion

- **Primary PCI is the default reperfusion strategy**; fibrinolysis with a pharmacoinvasive strategy is the alternative when timely primary PCI is not achievable (below).
  - Mechanism behind the time pressure: necrosis advances as a wavefront from subendocardium to epicardium; myocardial salvage, not just patency, depends on time to reperfusion.

### Fibrinolysis and the Pharmacoinvasive Strategy

- Use when timely primary PCI is not achievable; always followed by transfer to a PCI center.
- **Clopidogrel concurrently** with fibrinolysis to reduce death and MACE (COR 1, LOE A) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Parenteral anticoagulation for the duration of the hospital stay** (COR 1, LOE A); if no invasive approach is planned, **enoxaparin is preferred** (COR 1, LOE A), fondaparinux an alternative (COR 1, LOE B-R) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- [STREAM (2013)](https://pubmed.ncbi.nlm.nih.gov/23473396/)
  - RCT (n = 1,892); STEMI ≤3 h from symptom onset, primary PCI not possible within 1 h.
  - Prehospital tenecteplase (half dose at age ≥75 y after protocol amendment) + clopidogrel + enoxaparin, then angiography at 6-24 h (emergency angiography if fibrinolysis failed) vs primary PCI.
    - 30-day death, shock, HF, or reinfarction: 12.4% vs 14.3% (RR 0.86; 95% CI 0.68-1.09).
    - Emergency angiography needed in 36.3% of the fibrinolysis arm.
    - Intracranial hemorrhage 1.0% vs 0.2% (p = 0.04); 0.5% vs 0.3% after the age-based dose reduction.
  - Applicability: early presenters only; supports pharmacoinvasive therapy as an alternative when delay is unavoidable, not as a replacement for timely PCI.

### Resuscitated Cardiac Arrest

- Transfer by EMS preferentially to a primary PCI center (COR 1, LOE C-LD) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- Comatose after ROSC with unfavorable prognostic features: primary PCI may be reasonable after individualized assessment (COR 2b).
- **No STEMI and hemodynamically stable: immediate angiography not recommended** (COR 3: No Benefit, LOE A).

### Nonculprit Disease in Stable STEMI

- **Complete revascularization is recommended** in STEMI with multivessel disease after successful culprit PCI ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - [COMPLETE (2019)](https://pubmed.ncbi.nlm.nih.gov/31475795/)
    - RCT (n = 4,041); STEMI with multivessel disease after successful culprit PCI; median follow-up 3 y.
    - CV death or MI: 7.8% vs 10.5% (HR 0.74; 95% CI 0.60-0.91).
    - CV death, MI, or ischemia-driven revascularization: 8.9% vs 16.7% (HR 0.51; 95% CI 0.43-0.61).
    - Benefit independent of intended timing (during vs after index hospitalization; p interaction 0.62).
  - [FIRE (2023)](https://pubmed.ncbi.nlm.nih.gov/37634150/)
    - RCT (n = 1,445); MI (35.2% STEMI) with multivessel disease, **median age 80 y**; physiology-guided complete vs culprit-only.
    - 1-year death, MI, stroke, or any revascularization: 15.7% vs 21.0% (HR 0.73; 95% CI 0.57-0.93).
    - CV death or MI: 8.9% vs 13.5% (HR 0.64; 95% CI 0.47-0.88); safety composite (contrast AKI, stroke, bleeding) 22.5% vs 20.4% (p = 0.37).
    - Extends the complete revascularization benefit to older patients and to NSTEMI.

## Cardiogenic Shock

![Randomized trials in infarct-related cardiogenic shock](/assets/images/reference/acs/acs-cardiogenic-shock-trials.svg)

- **Emergency revascularization of the culprit vessel.**
  - [SHOCK (1999)](https://pubmed.ncbi.nlm.nih.gov/10460813/)
    - RCT (n = 302); shock from LV failure complicating MI; emergency revascularization (PCI or CABG) vs initial medical stabilization.
    - 30-day mortality 46.7% vs 56.0% (p = 0.11, primary endpoint not met); **6-month mortality 50.3% vs 63.1%** (p = 0.027).
- **Culprit-only PCI at the index procedure**: routine immediate multivessel PCI increased death or renal replacement therapy.
  - [CULPRIT-SHOCK (2017)](https://pubmed.ncbi.nlm.nih.gov/29083953/)
    - RCT (n = 706); AMI with shock and multivessel disease.
    - 30-day death or RRT: culprit-only 45.9% vs immediate multivessel 55.4% (RR 0.83; 95% CI 0.71-0.96); death alone RR 0.84 (0.72-0.98).
    - Proposed mechanism: added contrast, procedure time, and periprocedural ischemia in a patient with no physiologic reserve.
- **[Mechanical circulatory support](/reference/cardiology/heart-failure/mechanical-circulatory-support/)**
  - **Microaxial flow pump: reasonable in selected patients with [cardiogenic shock](/reference/cardiology/heart-failure/cardiogenic-shock/) to reduce death**, at the cost of more bleeding, limb ischemia, and renal failure than usual care; requires deliberate vascular access and weaning plans ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)). The supporting evidence is a single STEMI-only trial.
    - [DanGer Shock (2024)](https://pubmed.ncbi.nlm.nih.gov/38587239/)
      - RCT (n = 355 analyzed); **STEMI** with cardiogenic shock; Impella CP plus standard care vs standard care.
      - 180-day all-cause death 45.8% vs 58.5% (HR 0.74; 95% CI 0.55-0.99).
      - Composite safety events (severe bleeding, limb ischemia, hemolysis, device failure, worsening AR) 24.0% vs 6.2% (RR 4.74); RRT 41.9% vs 26.7%.
      - Selected population: the result should not be extrapolated to NSTEMI shock or to comatose post-arrest patients, who were not the enrolled phenotype.
  - **Routine IABP: no mortality benefit.**
    - [IABP-SHOCK II (2012)](https://pubmed.ncbi.nlm.nih.gov/22920912/): RCT (n = 600); 30-day mortality 39.7% vs 41.3% (RR 0.96; 95% CI 0.79-1.17); no difference in lactate, catecholamine dose, renal function, or ICU stay.
  - **Routine VA-ECMO: no mortality benefit, more complications.**
    - [ECLS-SHOCK (2023)](https://pubmed.ncbi.nlm.nih.gov/37634145/): RCT (n = 417 analyzed); 30-day death 47.8% vs 49.0% (RR 0.98; 95% CI 0.80-1.19); moderate or severe bleeding 23.4% vs 9.6%; peripheral vascular complications 11.0% vs 3.8%.
    - Mechanistic caveat: peripheral VA-ECMO raises LV afterload; without venting, LV distension and pulmonary edema can offset the perfusion benefit.

## NSTE-ACS: Invasive Strategy and Timing

- **Intermediate or high ischemic risk: invasive approach with intent to revascularize during the hospitalization** ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Low risk**: routine or selective invasive approach after further risk stratification, including CCTA or stress testing ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Early (<24 h) vs delayed timing**: no overall hard-endpoint benefit; benefit concentrated in the highest-risk patients.
  - [TIMACS (2009)](https://pubmed.ncbi.nlm.nih.gov/19458363/)
    - RCT (n = 3,031); angiography ≤24 h (median 14 h) vs ≥36 h (median 50 h).
    - 6-month death, MI, or stroke: 9.6% vs 11.3% (HR 0.85; 95% CI 0.68-1.06).
    - Death, MI, or refractory ischemia: 9.5% vs 12.9% (HR 0.72; 95% CI 0.58-0.89), driven by refractory ischemia.
    - Highest-risk third: HR 0.65 (0.48-0.89) vs 1.12 (0.81-1.56) in the lower two thirds (p heterogeneity 0.01).
  - [VERDICT (2018)](https://pubmed.ncbi.nlm.nih.gov/30565996/)
    - RCT (n = 2,147); angiography ≤12 h (median 4.7 h) vs 48-72 h (median 61.6 h); median follow-up 4.3 y.
    - Death, reinfarction, refractory ischemia, or HF admission: 27.5% vs 29.5% (HR 0.92; 95% CI 0.78-1.08).
    - **GRACE >140**: HR 0.81 (0.67-1.01; p interaction 0.023).
- **Multivessel NSTE-ACS: a complete revascularization strategy is recommended** ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)). CABG vs multivessel PCI depends on anatomic complexity and comorbidity.

## PCI Technique in ACS

- **Radial access preferred** to reduce bleeding, vascular complications, and death ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - [MATRIX (2015)](https://pubmed.ncbi.nlm.nih.gov/25791214/)
    - RCT (n = 8,404); ACS with or without STEMI.
    - MACE 8.8% vs 10.3% (RR 0.85; 95% CI 0.74-0.99; p = 0.031, not significant at the prespecified α of 0.025).
    - Net adverse clinical events 9.8% vs 11.7% (RR 0.83; 0.73-0.96), driven by BARC major bleeding (1.6% vs 2.3%) and all-cause death (1.6% vs 2.2%; RR 0.72; 0.53-0.99).
- **Intravascular imaging (IVUS or OCT) is recommended to guide PCI of complex lesions** ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **GP IIb/IIIa inhibitors**: not routine (COR 3: Harm, LOE B-R); adjunctive IV or intracoronary use is reasonable in selected cases during PCI (COR 2a, LOE C-LD), typically large thrombus burden or no-reflow ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Cangrelor** IV may be reasonable to reduce periprocedural ischemic events in P2Y12-naive patients (COR 2b, LOE B-R).

## Antithrombotic Therapy

### P2Y12 Inhibitors

- **[Ticagrelor or prasugrel](/reference/pharmacology/hematology-inflammation/antiplatelets/#d-p2y12) preferred over clopidogrel** in ACS undergoing PCI (COR 1) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)). Clopidogrel is reserved for intolerance, access barriers, OAC co-therapy, or fibrinolysis.

| | Clopidogrel | Prasugrel | Ticagrelor |
|---|---|---|---|
| **Mechanism** | Prodrug (two-step CYP activation, CYP2C19 dependent); irreversible | Prodrug (single-step activation); irreversible | Direct acting; reversible |
| **Dosing in pivotal trial** | 300-600 mg load, 75 mg daily | 60 mg load, 10 mg daily | 180 mg load, 90 mg twice daily |
| **Pivotal comparison** | Reference | [TRITON-TIMI 38 (2007)](https://pubmed.ncbi.nlm.nih.gov/17982182/) vs clopidogrel | [PLATO (2009)](https://pubmed.ncbi.nlm.nih.gov/19717846/) vs clopidogrel |
| **Ischemic efficacy** | Reference | CV death, MI, stroke 9.9% vs 12.1% (HR 0.81); stent thrombosis 1.1% vs 2.4% | Vascular death, MI, stroke 9.8% vs 11.7% (HR 0.84); all-cause death 4.5% vs 5.9% |
| **Bleeding** | Reference | TIMI major non-CABG 2.4% vs 1.8% (HR 1.32); fatal 0.4% vs 0.1% | Overall major 11.6% vs 11.2% (NS); non-CABG major 4.5% vs 3.8% |
| **Key population** | Any, including with OAC | PCI-scheduled moderate to high risk ACS; anatomy known | STEMI and NSTE-ACS, invasive or medical |
| **Practical limitations** | Variable response | Contraindicated with prior stroke or TIA | Dyspnea; twice daily; avoid aspirin >100 mg |

- **Prasugrel vs ticagrelor**: [ISAR-REACT 5 (2019)](https://pubmed.ncbi.nlm.nih.gov/31475799/)
  - Open-label RCT (n = 4,018); ACS with planned invasive evaluation.
  - 1-year death, MI, or stroke: ticagrelor 9.3% vs prasugrel 6.9% (HR 1.36; 95% CI 1.09-1.70); MI 4.8% vs 3.0%.
  - BARC 3-5 bleeding 5.4% vs 4.8% (HR 1.12; 0.83-1.51).
  - Limitations: open label; in NSTE-ACS prasugrel was given after anatomy was defined, whereas ticagrelor was given upstream, so the comparison is of strategies as much as drugs.
- **Pretreatment before angiography**
  - [ACCOAST (2013)](https://pubmed.ncbi.nlm.nih.gov/23991622/)
    - RCT (n = 4,033); troponin-positive NSTE-ACS with angiography planned at 2-48 h; prasugrel 30 mg pretreatment vs at PCI.
    - 7-day ischemic composite HR 1.02 (0.84-1.25); **TIMI major bleeding HR 1.90** (1.19-3.02); non-CABG TIMI major and life-threatening bleeding increased 3-fold and 6-fold.
  - Guideline: upstream clopidogrel or ticagrelor may be considered in NSTE-ACS when angiography is anticipated >24 h after presentation (COR 2b, LOE B-NR) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)). Rationale: pretreatment adds bleeding (and CABG delay) without ischemic benefit when the catheterization is imminent.

### Parenteral Anticoagulation

- NSTE-ACS: IV UFH (COR 1, LOE B-R); enoxaparin or fondaparinux are alternatives when an early invasive approach is not anticipated (COR 1, LOE B-R); continue until revascularization (COR 1, LOE C-LD) ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- During PCI: IV UFH (COR 1, LOE C-EO).
  - **STEMI with PCI: bivalirudin is an alternative to UFH to reduce mortality and bleeding** (COR 1, LOE B-R).
  - NSTE-ACS with PCI: bivalirudin may be reasonable as an alternative to UFH to reduce bleeding (COR 2b, LOE B-R). Any ACS with PCI: IV enoxaparin may be considered as an alternative to UFH (COR 2b, LOE B-R).
  - **Fondaparinux should not be used to support PCI** (COR 3: Harm, LOE B-R): catheter thrombosis, because it lacks direct anti-IIa activity. Supplemental UFH is required if a fondaparinux-treated patient goes to PCI.

### DAPT Duration and Bleeding Reduction

![Antiplatelet strategies after ACS](/assets/images/reference/acs/acs-dapt-strategies.svg)

- **Default: aspirin plus a P2Y12 inhibitor for at least 12 months** in patients not at high bleeding risk ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Transition to ticagrelor monotherapy at ≥1 month after PCI is recommended** in patients who tolerated DAPT with ticagrelor ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - Mechanism: once potent P2Y12 inhibition is established, aspirin adds little incremental platelet inhibition but adds GI mucosal injury.
  - [TWILIGHT (2019)](https://pubmed.ncbi.nlm.nih.gov/31556978/)
    - RCT (n = 7,119 randomized after 3 months of DAPT); high-risk PCI.
    - BARC 2, 3, or 5 bleeding: 4.0% vs 7.1% (HR 0.56; 95% CI 0.45-0.68); BARC 3 or 5: 1.0% vs 2.0%.
    - Death, MI, or stroke 3.9% in both arms (noninferior).
  - [ULTIMATE-DAPT (2024)](https://pubmed.ncbi.nlm.nih.gov/38599220/)
    - Double-blind RCT (n = 3,400); **ACS only**, event free after 1 month of DAPT; ticagrelor plus placebo vs ticagrelor plus aspirin, months 1-12.
    - Clinically relevant bleeding 2.1% vs 4.6% (HR 0.45; 95% CI 0.30-0.66); MACCE 3.6% vs 3.7% (HR 0.98; 0.69-1.39).

### ACS with an Indication for Oral Anticoagulation

- **Limit aspirin to the early post-PCI period; continue OAC plus a P2Y12 inhibitor.**
  - [AUGUSTUS (2019)](https://pubmed.ncbi.nlm.nih.gov/30883055/)
    - 2 × 2 factorial RCT (n = 4,614); AF with ACS or PCI, all on a P2Y12 inhibitor.
    - Apixaban vs VKA: major or CRNM bleeding 10.5% vs 14.7% (HR 0.69; 95% CI 0.58-0.81); death or hospitalization 23.5% vs 27.4%.
    - Aspirin vs placebo: bleeding 16.1% vs 9.0% (HR 1.89; 1.59-2.24); ischemic events similar.

## Secondary Prevention

### Lipid Lowering

- **LDL-C ≥70 mg/dL on a maximally tolerated statin: adding a [nonstatin agent](/reference/pharmacology/cardiovascular/lipid-therapy/) is recommended** ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **LDL-C 55-69 mg/dL: further intensification is reasonable** ([40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- Supporting evidence (lower LDL-C after ACS lowers events, without an observed floor):
  - [IMPROVE-IT (2015)](https://pubmed.ncbi.nlm.nih.gov/26039521/): RCT (n = 18,144) within 10 days of ACS; simvastatin plus ezetimibe vs simvastatin; time-averaged LDL-C 53.7 vs 69.5 mg/dL; 7-year primary composite 32.7% vs 34.7% (HR 0.936; 95% CI 0.89-0.99).
  - [ODYSSEY OUTCOMES (2018)](https://pubmed.ncbi.nlm.nih.gov/30403574/): RCT (n = 18,924) 1-12 months after ACS on high-intensity statin; alirocumab vs placebo; MACE 9.5% vs 11.1% (HR 0.85; 0.78-0.93); death 3.5% vs 4.1% (HR 0.85; 0.73-0.98). Larger absolute benefit with baseline LDL-C ≥100 mg/dL.
  - [FOURIER (2017)](https://pubmed.ncbi.nlm.nih.gov/28304224/): stable ASCVD rather than acute ACS (n = 27,564); evolocumab reduced LDL-C 59% to median 30 mg/dL; primary composite 9.8% vs 11.3% (HR 0.85; 0.79-0.92).

### Beta-Blockers

![Contemporary beta-blocker trials after MI](/assets/images/reference/acs/acs-beta-blocker-trials.svg)

- **LVEF ≤40% or HF**: indication unchanged (HFrEF evidence base).
- **LVEF ≥50% after revascularized MI: no benefit on hard outcomes.** The original mortality benefit came from large, pre-reperfusion infarcts with frequent arrhythmic death; contemporary infarcts are smaller and revascularized.
  - [REDUCE-AMI (2024)](https://pubmed.ncbi.nlm.nih.gov/38587241/)
    - Open-label RCT (n = 5,020); MI after angiography, LVEF ≥50%; metoprolol or bisoprolol vs none; median 3.5 y.
    - Death or MI: 7.9% vs 8.3% (HR 0.96; 95% CI 0.79-1.16). No signal of safety benefit or harm (bradycardia, AV block, hypotension, syncope, pacemaker composite 3.4% vs 3.2%).
  - [IPD meta-analysis (2026)](https://pubmed.ncbi.nlm.nih.gov/41211954/)
    - 5 open-label RCTs (REBOOT, REDUCE-AMI, BETAMI, DANBLOCK, CAPITAL-RCT); n = 17,801; LVEF ≥50%.
    - Death, MI, or HF: 8.1% vs 8.3% (HR 0.97; 95% CI 0.87-1.07); death HR 1.04 (0.89-1.21).
- **LVEF 40-49% (mildly reduced, no HF): benefit signal.**
  - [IPD meta-analysis (2025)](https://pubmed.ncbi.nlm.nih.gov/40897190/)
    - 4 RCTs; n = 1,885.
    - Death, MI, or HF: 32.6 vs 43.0 per 1,000 patient-years (HR 0.75; 95% CI 0.58-0.97); no between-trial heterogeneity.
- **Conflicting trials with LVEF >40% as the entry threshold**
  - [REBOOT (2025)](https://pubmed.ncbi.nlm.nih.gov/40888702/): open-label RCT (n = 8,438 analyzed); LVEF >40%; death, reinfarction, or HF hospitalization 22.5 vs 21.7 per 1,000 patient-years (HR 1.04; 95% CI 0.89-1.22).
  - [BETAMI-DANBLOCK (2025)](https://pubmed.ncbi.nlm.nih.gov/40888716/): open-label RCT (n = 5,574); LVEF ≥40%; death or MACE 14.2% vs 16.3% (HR 0.85; 0.75-0.98), driven by MI (5.0% vs 6.7%; HR 0.73); all-cause death 4.2% vs 4.4%.
  - Reconciliation: BETAMI-DANBLOCK used a broader composite (adding unplanned revascularization, ischemic stroke, HF, and malignant ventricular arrhythmias) and its benefit was driven by MI; the pooled LVEF ≥50% data are neutral. A reasonable reading is no routine long-term beta-blocker for LVEF ≥50% without another indication (angina, arrhythmia, hypertension), and benefit likely for LVEF 40-49%. These trials postdate the 2025 guideline's evidence review.

### Anti-Inflammatory Therapy

- **Colchicine after MI: conflicting trials.**
  - [COLCOT (2019)](https://pubmed.ncbi.nlm.nih.gov/31733140/)
    - RCT (n = 4,745) within 30 days of MI; colchicine 0.5 mg daily vs placebo; median 22.6 months.
    - Primary composite 5.5% vs 7.1% (HR 0.77; 95% CI 0.61-0.96), driven by stroke (HR 0.26) and urgent angina hospitalization (HR 0.50); CV death and MI not reduced.
    - Pneumonia 0.9% vs 0.4%.
  - [CLEAR (2025)](https://pubmed.ncbi.nlm.nih.gov/39555823/)
    - Factorial RCT (n = 7,062) started soon after MI; median 3 y.
    - Primary composite 9.1% vs 9.3% (HR 0.99; 95% CI 0.85-1.16) despite CRP lowering (adjusted difference −1.28 mg/L at 3 months).
    - Diarrhea 10.2% vs 6.6%.
  - Reading: the larger, longer CLEAR trial was neutral; COLCOT's benefit rested on soft components. Early post-MI colchicine is not a routine add-on.

### SGLT2 Inhibitors After MI

- Neutral on hard outcomes in post-MI patients without diabetes or HF; use for their established indications (HFrEF, diabetes, CKD).
  - [EMPACT-MI (2024)](https://pubmed.ncbi.nlm.nih.gov/38587237/): RCT (n = 6,522) at risk for HF after MI; empagliflozin vs placebo within 14 days; HF hospitalization or death 8.2% vs 9.1% (HR 0.90; 95% CI 0.76-1.06). First HF hospitalization HR 0.77 (0.60-0.98), a secondary finding.
  - [DAPA-MI (2024)](https://pubmed.ncbi.nlm.nih.gov/38320489/): RCT (n = 4,017) with impaired LV function, no diabetes or HF; primary endpoint converted to a win ratio (1.34) because of low event accrual, driven by cardiometabolic components; CV death or HF hospitalization 2.5% vs 2.6% (HR 0.95; 0.64-1.40).

### Other Measures

- **Influenza vaccination after MI**
  - [IAMI (2021)](https://pubmed.ncbi.nlm.nih.gov/34459211/)
    - Double-blind RCT (n = 2,571; stopped early for COVID-19); inactivated vaccine vs placebo shortly after MI.
    - 12-month death, MI, or stent thrombosis 5.3% vs 7.2% (HR 0.72; 95% CI 0.52-0.99); all-cause death 2.9% vs 4.9% (HR 0.59; 0.39-0.89).

## Other Resources

- [PowerPoint: ACS Survival Guide - Seaberg CAMC/WVU 2022](https://www.dropbox.com/scl/fi/cd76rcwo7wxofonpiyth4/Cards-ACS-Survival-Guide-Seaberg-2022.pptx?rlkey=1n9dbr552d9rh0nxy3flvgcfv&dl=0)

## References

1. Rao SV, et al. 2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary Syndromes. J Am Coll Cardiol. 2025;85:2135-2237. [40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/) (Circulation version [40014670](https://pubmed.ncbi.nlm.nih.gov/40014670/))
2. Thygesen K, et al. Fourth Universal Definition of Myocardial Infarction (2018). J Am Coll Cardiol. 2018. [30153967](https://pubmed.ncbi.nlm.nih.gov/30153967/)
3. Granger CB, et al. Predictors of hospital mortality in the Global Registry of Acute Coronary Events. Arch Intern Med. 2003;163:2345-53. [14581255](https://pubmed.ncbi.nlm.nih.gov/14581255/)
4. Glaeser J, et al. Comparison of the ESC 0/1-hour and High-STEACS 0/2-or-0/3-hour algorithms. J Am Coll Cardiol. 2026;87:2261-2278. [41706062](https://pubmed.ncbi.nlm.nih.gov/41706062/)
5. Hofmann R, et al. DETO2X-AMI. N Engl J Med. 2017;377:1240. [28844200](https://pubmed.ncbi.nlm.nih.gov/28844200/)
6. Armstrong PW, et al. STREAM. N Engl J Med. 2013;368:1379. [23473396](https://pubmed.ncbi.nlm.nih.gov/23473396/)
7. Mehta SR, et al. COMPLETE. N Engl J Med. 2019. [31475795](https://pubmed.ncbi.nlm.nih.gov/31475795/)
8. Biscaglia S, et al. FIRE. N Engl J Med. 2023;389:889. [37634150](https://pubmed.ncbi.nlm.nih.gov/37634150/)
9. Hochman JS, et al. SHOCK. N Engl J Med. 1999. [10460813](https://pubmed.ncbi.nlm.nih.gov/10460813/)
10. Thiele H, et al. CULPRIT-SHOCK. N Engl J Med. 2017. [29083953](https://pubmed.ncbi.nlm.nih.gov/29083953/)
11. Thiele H, et al. IABP-SHOCK II. N Engl J Med. 2012;367:1287. [22920912](https://pubmed.ncbi.nlm.nih.gov/22920912/)
12. Thiele H, et al. ECLS-SHOCK. N Engl J Med. 2023;389:1286. [37634145](https://pubmed.ncbi.nlm.nih.gov/37634145/)
13. Møller JE, et al. DanGer Shock. N Engl J Med. 2024;390:1382. [38587239](https://pubmed.ncbi.nlm.nih.gov/38587239/)
14. Mehta SR, et al. TIMACS. N Engl J Med. 2009. [19458363](https://pubmed.ncbi.nlm.nih.gov/19458363/)
15. Kofoed KF, et al. VERDICT. Circulation. 2018;138:2741. [30565996](https://pubmed.ncbi.nlm.nih.gov/30565996/)
16. Valgimigli M, et al. MATRIX. Lancet. 2015;385:2465. [25791214](https://pubmed.ncbi.nlm.nih.gov/25791214/)
17. Wiviott SD, et al. TRITON-TIMI 38. N Engl J Med. 2007. [17982182](https://pubmed.ncbi.nlm.nih.gov/17982182/)
18. Wallentin L, et al. PLATO. N Engl J Med. 2009. [19717846](https://pubmed.ncbi.nlm.nih.gov/19717846/)
19. Schüpke S, et al. ISAR-REACT 5. N Engl J Med. 2019. [31475799](https://pubmed.ncbi.nlm.nih.gov/31475799/)
20. Montalescot G, et al. ACCOAST. N Engl J Med. 2013;369:999. [23991622](https://pubmed.ncbi.nlm.nih.gov/23991622/)
21. Mehran R, et al. TWILIGHT. N Engl J Med. 2019;381:2032. [31556978](https://pubmed.ncbi.nlm.nih.gov/31556978/)
22. Ge Z, et al. ULTIMATE-DAPT. Lancet. 2024;403:1866. [38599220](https://pubmed.ncbi.nlm.nih.gov/38599220/)
23. Lopes RD, et al. AUGUSTUS. N Engl J Med. 2019;380:1509. [30883055](https://pubmed.ncbi.nlm.nih.gov/30883055/)
24. Cannon CP, et al. IMPROVE-IT. N Engl J Med. 2015. [26039521](https://pubmed.ncbi.nlm.nih.gov/26039521/)
25. Schwartz GG, et al. ODYSSEY OUTCOMES. N Engl J Med. 2018. [30403574](https://pubmed.ncbi.nlm.nih.gov/30403574/)
26. Sabatine MS, et al. FOURIER. N Engl J Med. 2017. [28304224](https://pubmed.ncbi.nlm.nih.gov/28304224/)
27. Yndigegn T, et al. REDUCE-AMI. N Engl J Med. 2024;390:1372. [38587241](https://pubmed.ncbi.nlm.nih.gov/38587241/)
28. Ibanez B, et al. REBOOT. N Engl J Med. 2025;393:1889-1900. [40888702](https://pubmed.ncbi.nlm.nih.gov/40888702/)
29. Munkhaugen J, et al. BETAMI-DANBLOCK. N Engl J Med. 2025;393:1901-1911. [40888716](https://pubmed.ncbi.nlm.nih.gov/40888716/)
30. Rossello X, et al. Beta-blockers after MI with mildly reduced LVEF: IPD meta-analysis. Lancet. 2025;406:1128-1137. [40897190](https://pubmed.ncbi.nlm.nih.gov/40897190/)
31. Kristensen AMD, et al. Beta-blockers after MI with normal LVEF: IPD meta-analysis. N Engl J Med. 2026;394:540-550. [41211954](https://pubmed.ncbi.nlm.nih.gov/41211954/)
32. Tardif JC, et al. COLCOT. N Engl J Med. 2019. [31733140](https://pubmed.ncbi.nlm.nih.gov/31733140/)
33. Jolly SS, et al. CLEAR (colchicine). N Engl J Med. 2025;392:633. [39555823](https://pubmed.ncbi.nlm.nih.gov/39555823/)
34. Butler J, et al. EMPACT-MI. N Engl J Med. 2024;390:1455. [38587237](https://pubmed.ncbi.nlm.nih.gov/38587237/)
35. James S, et al. DAPA-MI. NEJM Evid. 2024. [38320489](https://pubmed.ncbi.nlm.nih.gov/38320489/)
36. Fröbert O, et al. IAMI. Circulation. 2021;144:1476. [34459211](https://pubmed.ncbi.nlm.nih.gov/34459211/)
