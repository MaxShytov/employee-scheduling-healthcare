# Aida.med Test Transcripts

## Overview

This directory contains sample transcripts for testing the template detection and document filling pipeline. Each transcript simulates a realistic healthcare conversation.

---

## Test Files

| File | Template Type | Scenarios |
|------|---------------|-----------|
| [appointment-test-transcripts.md](appointment-test-transcripts.md) | Appointment | 3 scenarios |
| [nursing-assessment-test-transcripts.md](nursing-assessment-test-transcripts.md) | Nursing Assessment | 3 scenarios |
| [physician-note-test-transcripts.md](physician-note-test-transcripts.md) | Physician Note | 3 scenarios |

---

## Transcript Summary

### Appointment Transcripts (3)

| # | Scenario | Patient | Key Details |
|---|----------|---------|-------------|
| 1 | **New Appointment** | Robert Chen | New patient, headaches, scheduling with Dr. Williams |
| 2 | **Reschedule** | Maria Santos | Work conflict, moved BP follow-up to different day |
| 3 | **Cancel** | Jennifer Walsh | Moving out of state, requested medical records transfer |

### Nursing Assessment Transcripts (3)

| # | Scenario | Patient | Key Details |
|---|----------|---------|-------------|
| 1 | **Acute Illness** | Kevin O'Brien, 29M | Flu-like symptoms, fever 101.2°F, exposed roommate |
| 2 | **Chronic Disease** | Eleanor Thompson, 72F | Diabetes/HTN follow-up, elevated BP 148/92 |
| 3 | **Prenatal Visit** | Sarah Rodriguez, 29F | 10 weeks pregnant, morning sickness, first pregnancy |

### Physician Note Transcripts (3)

| # | Specialty | Patient | Diagnosis |
|---|-----------|---------|-----------|
| 1 | **Dentist** | Mr. Patterson | Periapical abscess, needs root canal |
| 2 | **Endocrinology** | Mr. Kowalski, 58M | Type 2 Diabetes, A1C 8.2%, adding new medication |
| 3 | **Orthopedics** | Male, 32 | Grade 2 ankle sprain (basketball injury) |

---

## Usage

### For Template Detection Testing

1. Extract the transcript text (between the ``` markers)
2. Send to the template detection prompt
3. Verify correct template is identified
4. Check confidence score is appropriate

### Expected Detection Results

| Transcript | Expected Template | Expected Confidence |
|------------|-------------------|---------------------|
| Appointment #1 | APPOINTMENT | >90% |
| Appointment #2 | APPOINTMENT | >90% |
| Appointment #3 | APPOINTMENT | >90% |
| Nursing #1 | NURSING_ASSESSMENT | >85% |
| Nursing #2 | NURSING_ASSESSMENT | >85% |
| Nursing #3 | NURSING_ASSESSMENT | >85% |
| Physician #1 | PHYSICIAN_NOTE | >85% |
| Physician #2 | PHYSICIAN_NOTE | >85% |
| Physician #3 | PHYSICIAN_NOTE | >85% |

### For Document Filling Testing

1. Use the detected (or known) template
2. Send transcript + template to the fill prompt
3. Verify all mentioned information is extracted
4. Check that unmentioned fields show "Not mentioned"
5. Verify proper medical terminology is used

---

## Testing Checklist

### Appointment Template
- [ ] Patient name extracted correctly
- [ ] Date of birth extracted (if mentioned)
- [ ] Phone number extracted
- [ ] Request type identified (New/Reschedule/Cancel)
- [ ] Reason for visit captured
- [ ] Scheduled date/time recorded
- [ ] Insurance information extracted (if mentioned)
- [ ] Action taken documented

### Nursing Assessment Template
- [ ] Vital signs extracted with correct values
- [ ] Abnormal values flagged with [ALERT]
- [ ] Chief complaint captured in patient's words
- [ ] Symptoms listed accurately
- [ ] Medications and allergies documented
- [ ] Pain assessment completed
- [ ] Patient questions for doctor noted

### Physician Note Template
- [ ] SOAP format maintained
- [ ] HPI includes all elements mentioned
- [ ] Physical exam findings documented
- [ ] Diagnosis clearly stated
- [ ] Treatment plan detailed
- [ ] Medications prescribed correctly
- [ ] Follow-up plan specified

---

## Notes

- Transcripts are designed to test various scenarios and edge cases
- Some transcripts intentionally omit information to test "Not mentioned" handling
- Conversations include realistic hesitations, interruptions, and conversational flow
- Medical content has been reviewed for clinical accuracy
