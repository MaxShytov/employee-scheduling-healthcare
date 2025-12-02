# PHYSICIAN ENCOUNTER NOTE

## Patient Information
- **Patient Name:** {{patient_name}}
- **Date of Birth:** {{dob}}
- **Age:** {{age}} | **Sex:** {{sex}}
- **MRN:** {{mrn}}
- **Date of Service:** {{date_of_service}}
- **Provider:** {{provider_name}}, {{credentials}}
- **Visit Type:** {{visit_type}}
- **Location:** {{location}}

---

# SUBJECTIVE

## Chief Complaint (CC)

{{chief_complaint}}

---

## History of Present Illness (HPI)

{{hpi_narrative}}

### HPI Elements
| Element | Details |
|---------|---------|
| **Onset** | {{onset}} |
| **Location** | {{location}} |
| **Duration** | {{duration}} |
| **Character** | {{character}} |
| **Aggravating Factors** | {{aggravating_factors}} |
| **Relieving Factors** | {{relieving_factors}} |
| **Timing** | {{timing}} |
| **Severity** | {{severity}} /10 |
| **Associated Symptoms** | {{associated_symptoms}} |
| **Context** | {{context}} |

---

## Review of Systems (ROS)

| System | Findings |
|--------|----------|
| **Constitutional** | {{ros_constitutional}} |
| **Eyes** | {{ros_eyes}} |
| **ENT** | {{ros_ent}} |
| **Cardiovascular** | {{ros_cardiovascular}} |
| **Respiratory** | {{ros_respiratory}} |
| **Gastrointestinal** | {{ros_gi}} |
| **Genitourinary** | {{ros_gu}} |
| **Musculoskeletal** | {{ros_musculoskeletal}} |
| **Integumentary (Skin)** | {{ros_skin}} |
| **Neurological** | {{ros_neurological}} |
| **Psychiatric** | {{ros_psychiatric}} |
| **Endocrine** | {{ros_endocrine}} |
| **Hematologic/Lymphatic** | {{ros_heme_lymph}} |
| **Allergic/Immunologic** | {{ros_allergy_immuno}} |

*All other systems reviewed and negative unless noted above.*

---

## Past Medical History (PMH)

{{pmh}}

## Past Surgical History (PSH)

{{psh}}

## Medications

### Current Medications
{{current_medications}}

### Medication Allergies
{{medication_allergies}}

### Other Allergies
{{other_allergies}}

---

## Family History (FH)

{{family_history}}

## Social History (SH)

- **Tobacco:** {{tobacco_history}}
- **Alcohol:** {{alcohol_history}}
- **Illicit Drugs:** {{drug_history}}
- **Occupation:** {{occupation}}
- **Exercise:** {{exercise}}
- **Diet:** {{diet}}
- **Living Situation:** {{living_situation}}
- **Marital Status:** {{marital_status}}

---

# OBJECTIVE

## Vital Signs

| Parameter | Value | Status |
|-----------|-------|--------|
| **Blood Pressure** | {{bp}} mmHg | {{bp_status}} |
| **Heart Rate** | {{hr}} bpm | {{hr_status}} |
| **Temperature** | {{temp}} °F | {{temp_status}} |
| **Respiratory Rate** | {{rr}} /min | {{rr_status}} |
| **SpO2** | {{spo2}} % | {{spo2_status}} |
| **Weight** | {{weight}} lbs | — |
| **Height** | {{height}} in | — |
| **BMI** | {{bmi}} | {{bmi_status}} |

---

## Physical Examination

### General Appearance
{{pe_general}}

### HEENT
- **Head:** {{pe_head}}
- **Eyes:** {{pe_eyes}}
- **Ears:** {{pe_ears}}
- **Nose:** {{pe_nose}}
- **Throat/Mouth:** {{pe_throat}}

### Neck
{{pe_neck}}

### Cardiovascular
{{pe_cardiovascular}}

### Respiratory
{{pe_respiratory}}

### Abdomen
{{pe_abdomen}}

### Musculoskeletal
{{pe_musculoskeletal}}

### Extremities
{{pe_extremities}}

### Neurological
{{pe_neurological}}

### Skin
{{pe_skin}}

### Psychiatric
{{pe_psychiatric}}

---

## Diagnostic Results

### Laboratory
{{lab_results}}

### Imaging
{{imaging_results}}

### Other Studies
{{other_studies}}

---

# ASSESSMENT

## Problem List / Diagnoses

| # | Diagnosis | ICD-10 | Status |
|---|-----------|--------|--------|
| 1 | {{diagnosis_1}} | {{icd10_1}} | {{status_1}} |
| 2 | {{diagnosis_2}} | {{icd10_2}} | {{status_2}} |
| 3 | {{diagnosis_3}} | {{icd10_3}} | {{status_3}} |

## Clinical Impression

{{clinical_impression}}

## Differential Diagnosis

{{differential_diagnosis}}

---

# PLAN

## Treatment Plan

{{treatment_plan}}

---

## Medications

### New Prescriptions
| Medication | Dosage | Frequency | Duration | Quantity | Refills |
|------------|--------|-----------|----------|----------|---------|
| {{new_rx_1}} | {{dose_1}} | {{freq_1}} | {{dur_1}} | {{qty_1}} | {{refill_1}} |
| {{new_rx_2}} | {{dose_2}} | {{freq_2}} | {{dur_2}} | {{qty_2}} | {{refill_2}} |

### Continued Medications
{{continued_medications}}

### Discontinued Medications
{{discontinued_medications}}

### Medication Changes
{{medication_changes}}

---

## Orders

### Laboratory Orders
{{lab_orders}}

### Imaging Orders
{{imaging_orders}}

### Other Orders
{{other_orders}}

---

## Referrals

| Specialty | Provider | Reason | Urgency |
|-----------|----------|--------|---------|
| {{referral_specialty_1}} | {{referral_provider_1}} | {{referral_reason_1}} | {{referral_urgency_1}} |

---

## Procedures Performed

{{procedures_performed}}

---

## Patient Education

- **Diagnosis Explained:** [ ] Yes [ ] No
- **Treatment Options Discussed:** [ ] Yes [ ] No
- **Risks/Benefits Reviewed:** [ ] Yes [ ] No
- **Patient Verbalized Understanding:** [ ] Yes [ ] No

### Education Topics Covered
{{education_topics}}

### Written Materials Provided
{{written_materials}}

---

## Follow-up

- **Return Visit:** {{followup_timing}}
- **Reason:** {{followup_reason}}
- **Sooner if:** {{return_precautions}}

---

## Disposition

{{disposition}}

---

## Time Spent

- **Total Face-to-Face Time:** {{face_to_face_time}} minutes
- **Time Spent on Counseling/Coordination:** {{counseling_time}} minutes ({{counseling_percentage}}%)

---

## Attestation

I personally performed the history and physical examination documented above and reviewed all data. The medical decision making and plan of care are my own.

**Provider Signature:** {{provider_name}}, {{credentials}}
**Date/Time:** {{signature_datetime}}
**Electronically Signed**

---

*Generated by Aida.med | Physician Module*
*Document ID: {{document_id}}*
