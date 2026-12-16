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

Overview of STEMI and NSTE-ACS (NSTEMI and unstable angina) from first medical contact through secondary prevention. Framework: [2025 ACC/AHA/ACEP/NAEMSP/SCAI ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/), which incorporates evidence published since the 2013 STEMI and 2014 NSTE-ACS guidelines and, with the 2021 revascularization guideline, retires and replaces the 2016 DAPT focused update. Its literature search ran July 2023 to April 2024, so several trials discussed below (REBOOT, BETAMI-DANBLOCK, CLEAR) postdate it.

Pathway-specific pages:

- [STEMI](/reference/cardiology/coronary-disease/acs/stemi/): ECG criteria and occlusion MI patterns, systems of care, primary PCI, fibrinolysis, resuscitated arrest, nonculprit disease, cardiogenic shock.
- [NSTE-ACS](/reference/cardiology/coronary-disease/acs/nste-acs/): definitions, ECG, invasive strategy and timing, setting-specific antithrombotic therapy, multivessel disease.
- [Post-MI Complications](/reference/cardiology/coronary-disease/acs/post-mi-complications/): mechanical complications, RV infarction, arrhythmias and ICD timing, pericarditis, LV thrombus.

## Definitions and Pathophysiology

- **Acute myocardial injury** = a rise and/or fall of cTn with at least one value above the **sex-specific 99th percentile URL**. **Myocardial infarction** = acute myocardial injury caused by myocardial ischemia ([Fifth Universal Definition of MI (2026)](https://pubmed.ncbi.nlm.nih.gov/42663357/)).
  - The 2026 definition replaces the [Fourth UDMI (2018)](https://pubmed.ncbi.nlm.nih.gov/30153967/) numbered types with three categories:
    - **Primary MI**: spontaneous MI from an acute coronary pathology (atherothrombosis, SCAD, embolism, vasospasm, late stent or graft failure). This is the ACS population.
    - **Secondary MI**: supply-demand mismatch from another acute condition (tachyarrhythmia, hypotension, hypoxemia, anemia, severe hypertension). Treat the trigger; ACS antithrombotic pathways do not apply.
    - **Procedure-related MI**: a coronary complication within 30 days of a cardiac procedure, with acute myocardial injury and imaging or angiographic evidence; replaces the multiple-of-URL thresholds of former types 4a and 5.
  - Injury without ischemic evidence is myocardial injury, not MI (sepsis, myocarditis, PE, CKD). Chronic injury is an elevated but stable cTn.
- **Unstable angina**: ischemic symptoms with MI excluded by serial cTn; increasingly uncommon with hs-cTn but still part of the ACS spectrum. Details: [NSTE-ACS definitions](/reference/cardiology/coronary-disease/acs/nste-acs/#definitions).
- **Why STEMI and NSTE-ACS differ mechanistically**
  - Occlusive thrombus with absent collateral flow produces transmural ischemia; the injury current points toward the epicardium and produces ST elevation in leads facing the territory.
  - Non-occlusive thrombus, distal embolization, or occlusion with collateral support produces subendocardial ischemia: ST depression, T inversion, or a normal ECG.
  - The ECG classification is a surrogate for coronary occlusion and is imperfect in both directions: up to 1 in 4 patients managed as NSTEMI have an occluded culprit ([Fifth Universal Definition of MI (2026)](https://pubmed.ncbi.nlm.nih.gov/42663357/)). STEMI criteria and occlusion MI patterns: [STEMI ECG diagnosis](/reference/cardiology/coronary-disease/acs/stemi/#stemi-equivalents-and-occlusion-mi-patterns).
  - Troponin can lag occlusion: in STEMI, cTn is below the 99th percentile in about 1 in 6 patients in the first hours ([Fifth Universal Definition of MI (2026)](https://pubmed.ncbi.nlm.nih.gov/42663357/)), so reperfusion decisions in STEMI do not wait for troponin.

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

## ACS Pathways

### STEMI

- **Reperfusion is the priority.** Primary PCI within 12 hours of symptom onset, with FMC-to-device ≤90 minutes (≤120 minutes when transfer is required) (COR 1, LOE A). Fibrinolysis, followed by transfer for a pharmacoinvasive strategy, when the anticipated delay to PCI exceeds 120 minutes (COR 1, LOE A) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Stable multivessel disease**: PCI of significant nonculprit stenoses after successful culprit PCI (COR 1, LOE A). **Cardiogenic shock**: culprit-only PCI at the index procedure.
- Details, trials, and fibrinolytic dosing: [STEMI](/reference/cardiology/coronary-disease/acs/stemi/); shock and MCS trials: [STEMI: Cardiogenic Shock](/reference/cardiology/coronary-disease/acs/stemi/#cardiogenic-shock).

### NSTE-ACS

- **Intermediate or high risk: invasive approach with intent to revascularize during the hospitalization** (COR 1, LOE A); **low risk: routine or selective invasive approach** (COR 1, LOE A) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Timing follows risk**: immediate (<2 h) for refractory angina, hemodynamic or electrical instability; early (<24 h) for high risk such as GRACE >140; before discharge otherwise. Timing table and the TIMACS and VERDICT trials: [NSTE-ACS](/reference/cardiology/coronary-disease/acs/nste-acs/#timing-of-angiography).
- **Multivessel disease**: complete revascularization strategy; [NSTE-ACS: Multivessel Disease](/reference/cardiology/coronary-disease/acs/nste-acs/#multivessel-disease).

### Complications

- Mechanical complications, RV infarction, arrhythmias, ICD timing, pericarditis, and LV thrombus: [Post-MI Complications](/reference/cardiology/coronary-disease/acs/post-mi-complications/).

## PCI Technique in ACS

- **Radial access is preferred over femoral** to reduce bleeding, vascular complications, and death (COR 1, LOE A) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - [MATRIX (2015)](https://pubmed.ncbi.nlm.nih.gov/25791214/)
    - RCT (n = 8,404); ACS with or without STEMI.
    - MACE 8.8% vs 10.3% (RR 0.85; 95% CI 0.74-0.99; p = 0.031, not significant at the prespecified α of 0.025).
    - Net adverse clinical events 9.8% vs 11.7% (RR 0.83; 0.73-0.96), driven by BARC major bleeding (1.6% vs 2.3%) and all-cause death (1.6% vs 2.2%; RR 0.72; 0.53-0.99).
- **Intravascular imaging (IVUS or OCT) to guide stenting of left main or complex lesions** to reduce ischemic events (COR 1, LOE A) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **GP IIb/IIIa inhibitors**: not routine (COR 3: Harm, LOE B-R); adjunctive use is reasonable in selected cases during PCI (COR 2a, LOE C-LD), typically large thrombus burden or no-reflow ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Cangrelor** IV may be reasonable to reduce periprocedural ischemic events in P2Y12-naive patients (COR 2b, LOE B-R).
- Aspiration thrombectomy and other STEMI-specific technique: [STEMI: Cath Lab Considerations](/reference/cardiology/coronary-disease/acs/stemi/#cath-lab-considerations-in-stemi).

## Antithrombotic Therapy

Coronary antithrombotic strategy across settings will be consolidated on its own CAD page; setting-specific recommendations are on [STEMI](/reference/cardiology/coronary-disease/acs/stemi/#antithrombotic-therapy-for-primary-pci) and [NSTE-ACS](/reference/cardiology/coronary-disease/acs/nste-acs/#antithrombotic-therapy-in-nste-acs).

### P2Y12 Inhibitors

- **[Ticagrelor or prasugrel](/reference/pharmacology/hematology-inflammation/antiplatelets/#d-p2y12) preferred over clopidogrel** in ACS undergoing PCI to reduce MACE and stent thrombosis (COR 1, LOE B-R) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)). Clopidogrel is reserved for intolerance, access barriers, OAC co-therapy, or fibrinolysis.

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
- **Pretreatment before angiography** in NSTE-ACS (COR 2b only when angiography is >24 h away) and the ACCOAST trial: [NSTE-ACS: P2Y12 Inhibitors](/reference/cardiology/coronary-disease/acs/nste-acs/#p2y12-inhibitors).

### Parenteral Anticoagulation

- **UFH is the default anticoagulant at PCI** (COR 1, LOE C-EO). Agent choice differs by setting: bivalirudin is COR 1 (mortality and bleeding) in STEMI but COR 2b (bleeding) in NSTE-ACS; enoxaparin is preferred after fibrinolysis or with a noninvasive strategy; **fondaparinux must not be used alone to support PCI** (COR 3: Harm, LOE B-R) because of catheter thrombosis ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- Full recommendations: [STEMI](/reference/cardiology/coronary-disease/acs/stemi/#antithrombotic-therapy-for-primary-pci) and [NSTE-ACS](/reference/cardiology/coronary-disease/acs/nste-acs/#parenteral-anticoagulation).

### DAPT Duration and Bleeding Reduction

![Antiplatelet strategies after ACS](/assets/images/reference/acs/acs-dapt-strategies.svg)

- **Default: aspirin plus an oral P2Y12 inhibitor for at least 1 year** in patients not at high bleeding risk (COR 1, LOE A) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Transition to ticagrelor monotherapy ≥1 month after PCI** is useful to reduce bleeding in patients who tolerated DAPT with ticagrelor (COR 1, LOE A).
  - Mechanism: once potent P2Y12 inhibition is established, aspirin adds little incremental platelet inhibition but adds GI mucosal injury.
  - [TWILIGHT (2019)](https://pubmed.ncbi.nlm.nih.gov/31556978/)
    - RCT (n = 7,119 randomized after 3 months of DAPT); high-risk PCI.
    - BARC 2, 3, or 5 bleeding: 4.0% vs 7.1% (HR 0.56; 95% CI 0.45-0.68); BARC 3 or 5: 1.0% vs 2.0%.
    - Death, MI, or stroke 3.9% in both arms (noninferior).
  - [ULTIMATE-DAPT (2024)](https://pubmed.ncbi.nlm.nih.gov/38599220/)
    - Double-blind RCT (n = 3,400); **ACS only**, event free after 1 month of DAPT; ticagrelor plus placebo vs ticagrelor plus aspirin, months 1-12.
    - Clinically relevant bleeding 2.1% vs 4.6% (HR 0.45; 95% CI 0.30-0.66); MACCE 3.6% vs 3.7% (HR 0.98; 0.69-1.39).
- **Proton pump inhibitor** with DAPT, an oral anticoagulant, or both in patients at high GI bleeding risk (COR 1, LOE A).
- **De-escalation** from ticagrelor or prasugrel to clopidogrel after 1 month may be reasonable to reduce bleeding (COR 2b, LOE B-R).
- **High bleeding risk**: single antiplatelet therapy (aspirin or a P2Y12 inhibitor) after 1 month may be reasonable (COR 2b, LOE B-R).

### ACS with an Indication for Oral Anticoagulation

- **Stop aspirin after 1-4 weeks of triple therapy; continue a P2Y12 inhibitor (preferably clopidogrel) plus the oral anticoagulant** to reduce bleeding (COR 1, LOE B-R). A DOAC is preferred over a VKA for most patients ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - [AUGUSTUS (2019)](https://pubmed.ncbi.nlm.nih.gov/30883055/)
    - 2 × 2 factorial RCT (n = 4,614); AF with ACS or PCI, all on a P2Y12 inhibitor.
    - Apixaban vs VKA: major or CRNM bleeding 10.5% vs 14.7% (HR 0.69; 95% CI 0.58-0.81); death or hospitalization 23.5% vs 27.4%.
    - Aspirin vs placebo: bleeding 16.1% vs 9.0% (HR 1.89; 1.59-2.24); ischemic events similar.
- LV thrombus after MI adds the same trade-off: [Post-MI Complications: LV Thrombus](/reference/cardiology/coronary-disease/acs/post-mi-complications/#lv-thrombus).

## In-Hospital Care

- **CICU admission** for ongoing angina, hemodynamic instability, uncontrolled arrhythmias, suboptimal reperfusion, or cardiogenic shock (COR 1, LOE C-EO) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **Telemetry** with duration set by arrhythmic risk (COR 1, LOE C-LD): ≤24 hours or until revascularization for low-risk patients, longer for intermediate or high risk.
- **Anemia**: transfusion to a hemoglobin ≥10 g/dL may be reasonable to reduce cardiovascular events (COR 2b, LOE B-R).
  - [MINT (2023)](https://pubmed.ncbi.nlm.nih.gov/37952133/)
    - RCT (n = 3,504); MI with hemoglobin <10 g/dL; restrictive (transfuse below 7-8 g/dL) vs liberal (transfuse below 10 g/dL).
    - 30-day death or recurrent MI: 16.9% vs 14.5% (RR 1.15; 95% CI 0.99-1.34; p = 0.07), primary endpoint not met. Death 9.9% vs 8.3% (RR 1.19; 0.96-1.47).
    - The direction of effect runs opposite to restrictive-strategy trials in other populations, which is why the guideline leans liberal in MI.
- **LVEF before discharge** to guide therapy and risk stratification (COR 1, LOE C-LD). TTE is preferred, especially after STEMI, because it also detects mechanical complications and LV thrombus; repeat at 6-12 weeks when LVEF is reduced to decide on an ICD ([Post-MI Complications](/reference/cardiology/coronary-disease/acs/post-mi-complications/#ventricular-arrhythmias-and-sudden-death)).
- **Early discharge** (<3 days) after primary PCI has not been associated with higher mortality in low-risk STEMI (for example, Zwolle score ≤3).
- **Discharge education** (Table 20): reason for admission, lifestyle, medications and adherence, symptom action plan, return to activity (including sexual activity, work, travel), depression and anxiety screening, and follow-up.
- **Cardiac rehabilitation**: refer to an outpatient program before discharge to reduce death, MI, and readmissions and improve function and QOL (COR 1, LOE A); home-based programs are a reasonable alternative (COR 2a, LOE B-R).

## Secondary Prevention

### Lipid Lowering

- **High-intensity statin** for all patients with ACS (COR 1, LOE A) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **LDL-C ≥70 mg/dL on a maximally tolerated statin: add a [nonstatin agent](/reference/pharmacology/cardiovascular/lipid-therapy/)** (COR 1, LOE A).
- **LDL-C 55-69 mg/dL on a maximally tolerated statin: adding a nonstatin agent is reasonable** (COR 2a, LOE B-R).
- **Statin intolerance**: nonstatin therapy (COR 1, LOE B-R).
- **Concurrent ezetimibe at statin initiation** may be considered (COR 2b, LOE B-R).
- **Fasting lipid panel 4-8 weeks** after starting or adjusting therapy (COR 1, LOE C-LD).
- Supporting evidence (lower LDL-C after ACS lowers events, without an observed floor):
  - [IMPROVE-IT (2015)](https://pubmed.ncbi.nlm.nih.gov/26039521/): RCT (n = 18,144) within 10 days of ACS; simvastatin plus ezetimibe vs simvastatin; time-averaged LDL-C 53.7 vs 69.5 mg/dL; 7-year primary composite 32.7% vs 34.7% (HR 0.936; 95% CI 0.89-0.99).
  - [ODYSSEY OUTCOMES (2018)](https://pubmed.ncbi.nlm.nih.gov/30403574/): RCT (n = 18,924) 1-12 months after ACS on high-intensity statin; alirocumab vs placebo; MACE 9.5% vs 11.1% (HR 0.85; 0.78-0.93); death 3.5% vs 4.1% (HR 0.85; 0.73-0.98). Larger absolute benefit with baseline LDL-C ≥100 mg/dL.
  - [FOURIER (2017)](https://pubmed.ncbi.nlm.nih.gov/28304224/): stable ASCVD rather than acute ACS (n = 27,564); evolocumab reduced LDL-C 59% to median 30 mg/dL; primary composite 9.8% vs 11.3% (HR 0.85; 0.79-0.92).

### Beta-Blockers

- **Early (<24 h) oral beta-blocker** in patients without contraindications to reduce reinfarction and ventricular arrhythmias (COR 1, LOE A) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - Contraindications: acute HF (Killip II-IV), low output or risk of cardiogenic shock, PR >0.24 s, second- or third-degree AV block without a pacemaker, severe bradycardia, active bronchospasm. Reassess after 24 hours if a contraindication was present.
  - The evidence for early use comes mostly from STEMI in the prereperfusion era; long-term therapy after revascularized MI with preserved LVEF was still under study when the guideline was written. Subsequent trials:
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

### RAAS Inhibition

- **ACEi or ARB in high-risk ACS** (LVEF ≤40%, hypertension, diabetes, or anterior STEMI) to reduce death and MACE (COR 1, LOE A); in patients not at high risk, reasonable to reduce MACE (COR 2a, LOE A). Do not combine an ACEi with an ARB ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
- **MRA with LVEF ≤40% and HF symptoms and/or diabetes** to reduce death and MACE (COR 1, LOE B-R).
  - [EPHESUS (2003)](https://pubmed.ncbi.nlm.nih.gov/12668699/)
    - RCT (n = 6,632); acute MI with LV dysfunction and HF (or diabetes); eplerenone 25-50 mg vs placebo on top of high background ACEi or ARB (86%) and beta-blocker (75%) use; mean 16 months.
    - All-cause death RR 0.85 (95% CI 0.75-0.96); sudden cardiac death RR 0.79 (0.64-0.97).
    - Serious hyperkalemia 5.5% vs 3.9%. Creatinine >2.5 mg/dL or K >5.0 mmol/L were exclusions.
- Drug details and the HF evidence base: [HF Pharmacotherapy](/reference/cardiology/heart-failure/hf-pharmacotherapy/#mineralocorticoid-receptor-antagonists).

### Anti-Inflammatory Therapy

- **Low-dose colchicine after ACS may be reasonable to reduce MACE** (COR 2b, LOE B-R) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)). The trials conflict:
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

- **No ACS-specific recommendation.** Neutral on hard outcomes in post-MI patients without diabetes or HF; start them at discharge for an established indication (HF, diabetes, CKD) rather than defer. Hold canagliflozin, dapagliflozin, and empagliflozin ≥3 days and ertugliflozin ≥4 days before planned surgery, including CABG ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - [EMPACT-MI (2024)](https://pubmed.ncbi.nlm.nih.gov/38587237/): RCT (n = 6,522) at risk for HF after MI; empagliflozin vs placebo within 14 days; HF hospitalization or death 8.2% vs 9.1% (HR 0.90; 95% CI 0.76-1.06). First HF hospitalization HR 0.77 (0.60-0.98), a secondary finding.
  - [DAPA-MI (2024)](https://pubmed.ncbi.nlm.nih.gov/38320489/): RCT (n = 4,017) with impaired LV function, no diabetes or HF; primary endpoint converted to a win ratio (1.34) because of low event accrual, driven by cardiometabolic components; CV death or HF hospitalization 2.5% vs 2.6% (HR 0.95; 0.64-1.40).

### Other Measures

- **Annual influenza vaccination** to reduce death and MACE (COR 1, LOE A) ([2025 ACC/AHA ACS Guideline](https://pubmed.ncbi.nlm.nih.gov/40013746/)).
  - [IAMI (2021)](https://pubmed.ncbi.nlm.nih.gov/34459211/)
    - Double-blind RCT (n = 2,571; stopped early for COVID-19); inactivated vaccine vs placebo shortly after MI.
    - 12-month death, MI, or stent thrombosis 5.3% vs 7.2% (HR 0.72; 95% CI 0.52-0.99); all-cause death 2.9% vs 4.9% (HR 0.59; 0.39-0.89).

## Other Resources

- [PowerPoint: ACS Survival Guide - Seaberg CAMC/WVU 2022](https://www.dropbox.com/scl/fi/cd76rcwo7wxofonpiyth4/Cards-ACS-Survival-Guide-Seaberg-2022.pptx?rlkey=1n9dbr552d9rh0nxy3flvgcfv&dl=0)

## References

1. Rao SV, et al. 2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary Syndromes. J Am Coll Cardiol. 2025;85:2135-2237. [40013746](https://pubmed.ncbi.nlm.nih.gov/40013746/) (Circulation version [40014670](https://pubmed.ncbi.nlm.nih.gov/40014670/))
2. Fifth Universal Definition of Myocardial Infarction (2026). J Am Coll Cardiol. 2026. [42663357](https://pubmed.ncbi.nlm.nih.gov/42663357/) (Global Heart full text [42666939](https://pubmed.ncbi.nlm.nih.gov/42666939/))
3. Thygesen K, et al. Fourth Universal Definition of Myocardial Infarction (2018). J Am Coll Cardiol. 2018. [30153967](https://pubmed.ncbi.nlm.nih.gov/30153967/)
4. Granger CB, et al. Predictors of hospital mortality in the Global Registry of Acute Coronary Events. Arch Intern Med. 2003;163:2345-53. [14581255](https://pubmed.ncbi.nlm.nih.gov/14581255/)
5. Glaeser J, et al. Comparison of the ESC 0/1-hour and High-STEACS 0/2-or-0/3-hour algorithms. J Am Coll Cardiol. 2026;87:2261-2278. [41706062](https://pubmed.ncbi.nlm.nih.gov/41706062/)
6. Hofmann R, et al. DETO2X-AMI. N Engl J Med. 2017;377:1240. [28844200](https://pubmed.ncbi.nlm.nih.gov/28844200/)
7. Valgimigli M, et al. MATRIX. Lancet. 2015;385:2465. [25791214](https://pubmed.ncbi.nlm.nih.gov/25791214/)
8. Wiviott SD, et al. TRITON-TIMI 38. N Engl J Med. 2007. [17982182](https://pubmed.ncbi.nlm.nih.gov/17982182/)
9. Wallentin L, et al. PLATO. N Engl J Med. 2009. [19717846](https://pubmed.ncbi.nlm.nih.gov/19717846/)
10. Schüpke S, et al. ISAR-REACT 5. N Engl J Med. 2019. [31475799](https://pubmed.ncbi.nlm.nih.gov/31475799/)
11. Mehran R, et al. TWILIGHT. N Engl J Med. 2019;381:2032. [31556978](https://pubmed.ncbi.nlm.nih.gov/31556978/)
12. Ge Z, et al. ULTIMATE-DAPT. Lancet. 2024;403:1866. [38599220](https://pubmed.ncbi.nlm.nih.gov/38599220/)
13. Lopes RD, et al. AUGUSTUS. N Engl J Med. 2019;380:1509. [30883055](https://pubmed.ncbi.nlm.nih.gov/30883055/)
14. Cannon CP, et al. IMPROVE-IT. N Engl J Med. 2015. [26039521](https://pubmed.ncbi.nlm.nih.gov/26039521/)
15. Schwartz GG, et al. ODYSSEY OUTCOMES. N Engl J Med. 2018. [30403574](https://pubmed.ncbi.nlm.nih.gov/30403574/)
16. Sabatine MS, et al. FOURIER. N Engl J Med. 2017. [28304224](https://pubmed.ncbi.nlm.nih.gov/28304224/)
17. Yndigegn T, et al. REDUCE-AMI. N Engl J Med. 2024;390:1372. [38587241](https://pubmed.ncbi.nlm.nih.gov/38587241/)
18. Ibanez B, et al. REBOOT. N Engl J Med. 2025;393:1889-1900. [40888702](https://pubmed.ncbi.nlm.nih.gov/40888702/)
19. Munkhaugen J, et al. BETAMI-DANBLOCK. N Engl J Med. 2025;393:1901-1911. [40888716](https://pubmed.ncbi.nlm.nih.gov/40888716/)
20. Rossello X, et al. Beta-blockers after MI with mildly reduced LVEF: IPD meta-analysis. Lancet. 2025;406:1128-1137. [40897190](https://pubmed.ncbi.nlm.nih.gov/40897190/)
21. Kristensen AMD, et al. Beta-blockers after MI with normal LVEF: IPD meta-analysis. N Engl J Med. 2026;394:540-550. [41211954](https://pubmed.ncbi.nlm.nih.gov/41211954/)
22. Tardif JC, et al. COLCOT. N Engl J Med. 2019. [31733140](https://pubmed.ncbi.nlm.nih.gov/31733140/)
23. Jolly SS, et al. CLEAR (colchicine). N Engl J Med. 2025;392:633. [39555823](https://pubmed.ncbi.nlm.nih.gov/39555823/)
24. Butler J, et al. EMPACT-MI. N Engl J Med. 2024;390:1455. [38587237](https://pubmed.ncbi.nlm.nih.gov/38587237/)
25. James S, et al. DAPA-MI. NEJM Evid. 2024. [38320489](https://pubmed.ncbi.nlm.nih.gov/38320489/)
26. Fröbert O, et al. IAMI. Circulation. 2021;144:1476. [34459211](https://pubmed.ncbi.nlm.nih.gov/34459211/)
27. Carson JL, et al. MINT. N Engl J Med. 2023;389:2446-2456. [37952133](https://pubmed.ncbi.nlm.nih.gov/37952133/)
28. Pitt B, et al. EPHESUS. N Engl J Med. 2003;348:1309-1321. [12668699](https://pubmed.ncbi.nlm.nih.gov/12668699/)
