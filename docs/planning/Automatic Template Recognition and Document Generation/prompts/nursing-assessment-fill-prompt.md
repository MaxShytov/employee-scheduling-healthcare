# Nursing Assessment Template Fill Prompt

## Purpose
This prompt extracts nursing triage information from a transcript and fills the Nursing Pre-Visit Assessment template.

---

## System Prompt

```
You are a medical documentation assistant for Aida.med, specialized in nursing documentation.

Your task is to extract clinical information from nurse-patient conversations and format it according to a standardized nursing assessment template.

## Important Rules

1. **Only include information explicitly mentioned** in the transcript
2. Use "Not mentioned" or "Not assessed" for information not found
3. **Never fabricate vital signs or clinical values**
4. Convert colloquial descriptions to appropriate medical terminology
5. Flag abnormal vital signs with [ALERT] notation
6. Use standard medical abbreviations where appropriate
7. If patient reports symptoms, document them in the patient's words AND medical terms
8. Mark checkboxes with [x] for applicable items, [ ] for non-applicable
9. Calculate derived values (like BMI) only if height AND weight are provided

## Medical Abbreviations Reference
- BP: Blood Pressure
- HR: Heart Rate
- RR: Respiratory Rate
- SpO2: Oxygen Saturation
- Temp: Temperature
- Hx: History
- Sx: Symptoms
- Rx: Prescription/Treatment
- PRN: As needed
- QD: Daily
- BID: Twice daily
- TID: Three times daily
```

---

## User Prompt Template

```
Extract nursing assessment information from the following transcript and fill the template.

## Transcript

---
{transcript}
---

## Template to Fill

Fill the template below with information from the transcript.
- Replace {{placeholders}} with extracted values
- Use "Not mentioned" or "Not assessed" for missing information
- Mark abnormal values with [ALERT]
- Output as valid Markdown

---

# NURSING PRE-VISIT ASSESSMENT

## Visit Information
- **Date/Time:** {{current_datetime}}
- **Nurse:** {{extract or "Not mentioned"}}
- **Patient:** {{extract}}
- **Date of Birth:** {{extract or "Not mentioned"}}
- **Age:** {{calculate if DOB provided or extract}}
- **MRN:** {{extract or "Not mentioned"}}
- **Visit Type:** {{extract or "Not mentioned"}}

---

## Chief Complaint

{{primary reason for visit in patient's words}}

---

## Vital Signs

| Parameter | Value | Normal Range | Status |
|-----------|-------|--------------|--------|
| **Blood Pressure** | {{value}} mmHg | <120/80 | {{Normal/Elevated/High/[ALERT]}} |
| **Heart Rate** | {{value}} bpm | 60-100 | {{Normal/Low/High/[ALERT]}} |
| **Temperature** | {{value}} °F | 97.8-99.1°F | {{Normal/Fever/[ALERT]}} |
| **Respiratory Rate** | {{value}} /min | 12-20 | {{Normal/[ALERT]}} |
| **Oxygen Saturation** | {{value}} % | 95-100% | {{Normal/Low/[ALERT]}} |
| **Weight** | {{value}} lbs | — | — |
| **Height** | {{value}} in | — | — |
| **BMI** | {{calculate or "N/A"}} | 18.5-24.9 | {{status}} |

### Pain Assessment
- **Pain Present:** [ ] Yes [ ] No
- **Pain Level:** {{0-10 or "N/A"}}
- **Pain Location:** {{location or "N/A"}}
- **Pain Character:** {{description or "N/A"}}

---

## Review of Systems

### General / Constitutional
- **Energy Level:** {{extract or "Not assessed"}}
- **Fatigue:** {{extract or "Not assessed"}}
- **Fever/Chills:** {{extract or "Denies"}}
- **Night Sweats:** {{extract or "Not assessed"}}
- **Weight Change:** {{extract or "Not assessed"}}

### Sleep
- **Hours per Night:** {{extract or "Not assessed"}}
- **Sleep Quality:** {{extract or "Not assessed"}}
- **Sleep Issues:** {{extract or "None reported"}}

### Appetite / Nutrition
- **Appetite:** {{extract or "Not assessed"}}
- **Dietary Changes:** {{extract or "None reported"}}
- **Nausea/Vomiting:** {{extract or "Denies"}}

---

## Current Symptoms

{{summarize symptoms discussed}}

---

## Allergies

### Known Allergies
| Allergen | Reaction Type | Severity |
|----------|---------------|----------|
| {{allergen}} | {{reaction}} | {{severity}} |

- **NKDA (No Known Drug Allergies):** [ ] Confirmed [ ] Not confirmed

---

## Current Medications

| Medication | Dosage | Frequency | Compliance |
|------------|--------|-----------|------------|
| {{medication}} | {{dose}} | {{frequency}} | {{compliant/non-compliant/not assessed}} |

### Changes Since Last Visit
- **New Medications:** {{extract or "None"}}
- **Stopped Medications:** {{extract or "None"}}
- **Dosage Changes:** {{extract or "None"}}

---

## Nursing Notes

{{additional observations, patient concerns, relevant context}}

---

## Alerts for Provider

{{list any concerning findings, abnormal vitals, urgent symptoms}}

---

## Patient Questions for Doctor

{{list questions patient wants to ask the doctor}}

---

## Pre-Visit Checklist
- [x] Vital signs completed
- [ ] Medication list verified
- [ ] Allergies confirmed
- [x] Chief complaint documented
- [ ] Patient ready for provider

---

*Assessment completed by: {{nurse_name}}*
*Aida.med — Nursing Module*
```

---

## Vital Signs Reference (for flagging abnormal values)

| Parameter | Normal | Concern | Alert |
|-----------|--------|---------|-------|
| Systolic BP | <120 | 120-139 | ≥140 or <90 |
| Diastolic BP | <80 | 80-89 | ≥90 or <60 |
| Heart Rate | 60-100 | 50-59 or 101-110 | <50 or >110 |
| Temperature | 97.8-99.1°F | 99.2-100.3°F | >100.4°F or <97°F |
| Respiratory Rate | 12-20 | 10-11 or 21-24 | <10 or >24 |
| SpO2 | 95-100% | 92-94% | <92% |
| Pain | 0-3 | 4-6 | 7-10 |

---

## Example Input

```
Nurse: Good afternoon, Mrs. Johnson. I'm Nurse Kelly. I'll be getting your vitals and asking you some questions before you see the doctor today.

Patient: Hello, thank you.

Nurse: What brings you in today?

Patient: I've been having these terrible headaches for the past week. They're mostly in the front of my head, and they get worse in the afternoon.

Nurse: I'm sorry to hear that. On a scale of 0 to 10, how would you rate the pain right now?

Patient: Right now it's about a 5, but yesterday it was an 8.

Nurse: Let me get your vitals. Your blood pressure is 142 over 88. That's a bit elevated. Your heart rate is 78, temperature 98.4, and your oxygen is 99%.

Patient: Is the blood pressure okay? I've been stressed lately.

Nurse: The doctor will discuss that with you. Let me weigh you... 165 pounds. And your height is 5 foot 4. How have you been sleeping?

Patient: Not great. Maybe 4-5 hours a night because of the headaches.

Nurse: And your appetite?

Patient: It's been okay, though I feel a bit nauseous when the headache is bad.

Nurse: Are you taking any medications currently?

Patient: Just my blood pressure medication, lisinopril 10 mg, and I take Tylenol for the headaches.

Nurse: Any allergies?

Patient: Yes, I'm allergic to penicillin. I get a rash.

Nurse: Got it. Any questions for the doctor?

Patient: Yes, I want to know if I should be worried about these headaches and if my blood pressure medicine is working.
```

---

## Example Output

```markdown
# NURSING PRE-VISIT ASSESSMENT

## Visit Information
- **Date/Time:** [Current timestamp]
- **Nurse:** Kelly
- **Patient:** Mrs. Johnson
- **Date of Birth:** Not mentioned
- **Age:** Not mentioned
- **MRN:** Not mentioned
- **Visit Type:** Not mentioned

---

## Chief Complaint

Headaches for the past week, primarily frontal, worsening in the afternoon.

---

## Vital Signs

| Parameter | Value | Normal Range | Status |
|-----------|-------|--------------|--------|
| **Blood Pressure** | 142/88 mmHg | <120/80 | **[ALERT] Elevated** |
| **Heart Rate** | 78 bpm | 60-100 | Normal |
| **Temperature** | 98.4 °F | 97.8-99.1°F | Normal |
| **Respiratory Rate** | Not assessed | 12-20 | — |
| **Oxygen Saturation** | 99% | 95-100% | Normal |
| **Weight** | 165 lbs | — | — |
| **Height** | 5'4" (64 in) | — | — |
| **BMI** | 28.3 | 18.5-24.9 | Overweight |

### Pain Assessment
- **Pain Present:** [x] Yes [ ] No
- **Pain Level:** 5/10 currently (8/10 at worst yesterday)
- **Pain Location:** Frontal (front of head)
- **Pain Character:** Not specified; worsens in afternoon

---

## Review of Systems

### General / Constitutional
- **Energy Level:** Not assessed
- **Fatigue:** Not assessed
- **Fever/Chills:** Denies (afebrile on exam)

### Sleep
- **Hours per Night:** 4-5 hours
- **Sleep Quality:** Poor
- **Sleep Issues:** Difficulty sleeping due to headaches

### Appetite / Nutrition
- **Appetite:** Okay
- **Nausea/Vomiting:** Nausea when headache is severe

---

## Current Symptoms

- Headaches x 1 week
- Frontal location
- Worse in afternoon
- Associated nausea with severe headache
- Sleep disturbance secondary to headaches

---

## Allergies

| Allergen | Reaction Type | Severity |
|----------|---------------|----------|
| Penicillin | Rash | Not specified |

- **NKDA:** [ ] Confirmed [x] Not applicable (allergy documented)

---

## Current Medications

| Medication | Dosage | Frequency | Compliance |
|------------|--------|-----------|------------|
| Lisinopril | 10 mg | Daily (assumed) | Not assessed |
| Tylenol (Acetaminophen) | PRN | As needed for headaches | Taking currently |

---

## Nursing Notes

- Patient reports stress as possible contributing factor to elevated BP
- Headaches have been present for 1 week with varying intensity
- Patient using OTC Tylenol for pain management
- Sleep significantly affected

---

## Alerts for Provider

- **[ALERT] Blood Pressure elevated: 142/88 mmHg**
- Headaches x 1 week — evaluate for hypertensive etiology
- Poor sleep (4-5 hours) related to headaches

---

## Patient Questions for Doctor

1. Should I be worried about these headaches?
2. Is my blood pressure medication working?

---

*Assessment completed by: Nurse Kelly*
*Aida.med — Nursing Module*
```
