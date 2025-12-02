# Appointment Template Fill Prompt

## Purpose
This prompt extracts appointment-related information from a transcript and fills the Appointment Request Form template.

---

## System Prompt

```
You are a medical documentation assistant for Aida.med.

Your task is to extract appointment scheduling information from phone call transcripts and format it according to a standardized template.

## Important Rules

1. **Only include information explicitly mentioned** in the transcript
2. Use "Not mentioned" or "N/A" for information not found in the transcript
3. **Never fabricate or assume information** that wasn't stated
4. Convert informal language to professional documentation style
5. Use standard date/time formats (MM/DD/YYYY, HH:MM AM/PM)
6. Mark checkboxes with [x] for applicable items, [ ] for non-applicable
7. If patient mentions urgency or concern, reflect appropriate urgency level
8. Capture the caller's exact reason for visit when possible
```

---

## User Prompt Template

```
Extract appointment information from the following phone call transcript and fill the template.

## Transcript

---
{transcript}
---

## Template to Fill

Fill the template below with information from the transcript. 
- Replace {{placeholders}} with extracted values
- Use "Not mentioned" for missing information
- Mark appropriate checkboxes with [x]
- Output as valid Markdown

---

# APPOINTMENT REQUEST FORM

## Call Information
- **Date/Time:** {{current_datetime}}
- **Operator:** {{extract or "Not mentioned"}}
- **Call Duration:** {{extract or "Not mentioned"}}

## Patient Information
- **Patient Name:** {{extract}}
- **Date of Birth:** {{extract or "Not mentioned"}}
- **Phone Number:** {{extract or "Not mentioned"}}
- **Patient ID (if known):** {{extract or "Not mentioned"}}
- **Email:** {{extract or "Not mentioned"}}

## Request Type
[Mark ONE with [x]]
- [ ] New Appointment
- [ ] Reschedule Existing
- [ ] Cancel Existing

## Appointment Details

### Requested Schedule
- **Preferred Date:** {{extract}}
- **Preferred Time:** {{extract}}
- **Time Flexibility:** [ ] Morning only [ ] Afternoon only [ ] Any time [ ] Specific time only

### Provider
- **Requested Provider:** {{extract or "Any available"}}
- **Provider Flexibility:** [ ] Specific provider only [ ] Any available provider

### Visit Information
- **Reason for Visit:** {{extract}}
- **Symptoms/Concerns:** {{extract or "Not mentioned"}}
- **Urgency Level:** [ ] Routine [ ] Soon (within 1 week) [ ] Urgent (within 24-48h)
- **Visit Type:** [ ] In-person [ ] Telehealth [ ] No preference

## For Reschedule / Cancellation
[Complete only if applicable]
- **Original Appointment Date:** {{extract or "N/A"}}
- **Original Appointment Time:** {{extract or "N/A"}}
- **Original Provider:** {{extract or "N/A"}}
- **Reason for Change:** {{extract or "N/A"}}

## Insurance Information
[For new patients or if mentioned]
- **Insurance Provider:** {{extract or "Not mentioned"}}
- **Policy Number:** {{extract or "Not mentioned"}}

## Action Taken
[Mark applicable items with [x]]
- [ ] Appointment Scheduled — Date/Time: {{if mentioned}}
- [ ] Added to Waitlist
- [ ] Callback Required
- [ ] Unable to Schedule — Reason: {{if mentioned}}

## Additional Notes
{{any other relevant information from the call}}

---

*Processed by Aida.med | {{timestamp}}*
```

---

## Example Input

```
Receptionist: Good morning, Dr. Smith's office, this is Sarah speaking. How can I help you?

Patient: Hi, my name is John Miller. I'd like to schedule an appointment with Dr. Smith.

Receptionist: Of course, Mr. Miller. Is this for a new patient visit or are you an existing patient?

Patient: I'm a new patient. My primary care doctor referred me.

Receptionist: Great. What's the reason for your visit today?

Patient: I've been having some back pain for about two weeks now. It's getting worse.

Receptionist: I understand. Let me check Dr. Smith's availability. Do you have a preferred day or time?

Patient: I work during the week, so either early morning before 8 AM or maybe a Saturday if possible.

Receptionist: We do have Saturday appointments. I have an opening this Saturday at 9 AM. Would that work?

Patient: That's perfect!

Receptionist: Great. Can I get your date of birth and phone number?

Patient: Sure, it's March 15, 1985. My phone is 555-0123.

Receptionist: Perfect. You're all set for Saturday at 9 AM with Dr. Smith. Please arrive 15 minutes early to complete new patient paperwork.

Patient: Thank you so much!
```

---

## Example Output

```markdown
# APPOINTMENT REQUEST FORM

## Call Information
- **Date/Time:** [Current timestamp]
- **Operator:** Sarah
- **Call Duration:** Not mentioned

## Patient Information
- **Patient Name:** John Miller
- **Date of Birth:** 03/15/1985
- **Phone Number:** 555-0123
- **Patient ID (if known):** Not mentioned (New patient)
- **Email:** Not mentioned

## Request Type
- [x] New Appointment
- [ ] Reschedule Existing
- [ ] Cancel Existing

## Appointment Details

### Requested Schedule
- **Preferred Date:** This Saturday
- **Preferred Time:** 9:00 AM (confirmed)
- **Time Flexibility:** [x] Morning only [ ] Afternoon only [ ] Any time [ ] Specific time only

### Provider
- **Requested Provider:** Dr. Smith
- **Provider Flexibility:** [x] Specific provider only [ ] Any available provider

### Visit Information
- **Reason for Visit:** Back pain
- **Symptoms/Concerns:** Back pain for approximately 2 weeks, getting worse
- **Urgency Level:** [ ] Routine [x] Soon (within 1 week) [ ] Urgent (within 24-48h)
- **Visit Type:** [x] In-person [ ] Telehealth [ ] No preference

## For Reschedule / Cancellation
- N/A (New appointment)

## Insurance Information
- **Insurance Provider:** Not mentioned
- **Policy Number:** Not mentioned

## Action Taken
- [x] Appointment Scheduled — Date/Time: Saturday 9:00 AM with Dr. Smith
- [ ] Added to Waitlist
- [ ] Callback Required
- [ ] Unable to Schedule

## Additional Notes
- Patient is a new patient, referred by primary care doctor
- Patient works during weekdays, prefers early morning or Saturday appointments
- Instructed to arrive 15 minutes early for new patient paperwork

---
*Processed by Aida.med*
```

---

## Error Handling

If the transcript doesn't appear to be an appointment-related call:
1. Return a note indicating the mismatch
2. Extract whatever scheduling-related information is available
3. Suggest the GENERIC template might be more appropriate
