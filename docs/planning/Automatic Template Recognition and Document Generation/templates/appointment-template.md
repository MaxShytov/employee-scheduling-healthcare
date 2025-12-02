# APPOINTMENT REQUEST FORM

## Call Information
- **Date/Time:** {{datetime}}
- **Operator:** {{operator_name}}
- **Call Duration:** {{duration}}

---

## Patient Information
- **Patient Name:** {{patient_name}}
- **Date of Birth:** {{dob}}
- **Phone Number:** {{phone}}
- **Patient ID (if known):** {{patient_id}}
- **Email:** {{email}}

---

## Request Type

- [ ] **New Appointment**
- [ ] **Reschedule Existing**
- [ ] **Cancel Existing**

---

## Appointment Details

### Requested Schedule
- **Preferred Date:** {{requested_date}}
- **Preferred Time:** {{requested_time}}
- **Time Flexibility:** [ ] Morning only [ ] Afternoon only [ ] Any time [ ] Specific time only

### Provider
- **Requested Provider:** {{provider_name}}
- **Provider Flexibility:** [ ] Specific provider only [ ] Any available provider

### Visit Information
- **Reason for Visit:** {{visit_reason}}
- **Symptoms/Concerns:** {{symptoms}}
- **Urgency Level:** [ ] Routine [ ] Soon (within 1 week) [ ] Urgent (within 24-48h)
- **Visit Type:** [ ] In-person [ ] Telehealth [ ] No preference

---

## For Reschedule / Cancellation

*(Complete only if rescheduling or canceling)*

- **Original Appointment Date:** {{original_date}}
- **Original Appointment Time:** {{original_time}}
- **Original Provider:** {{original_provider}}
- **Reason for Change:** {{change_reason}}

---

## Insurance Information

*(For new patients or insurance updates)*

- **Insurance Provider:** {{insurance_provider}}
- **Policy Number:** {{policy_number}}
- **Group Number:** {{group_number}}
- **Subscriber Name:** {{subscriber_name}}
- **Subscriber DOB:** {{subscriber_dob}}

---

## Special Requirements

- **Interpreter Needed:** [ ] Yes — Language: {{language}} [ ] No
- **Accessibility Needs:** {{accessibility_needs}}
- **Other Special Requests:** {{special_requests}}

---

## Action Taken

- [ ] **Appointment Scheduled**
  - Confirmed Date: {{confirmed_date}}
  - Confirmed Time: {{confirmed_time}}
  - Provider: {{confirmed_provider}}
  - Confirmation Number: {{confirmation_number}}

- [ ] **Added to Waitlist**
  - Position: {{waitlist_position}}
  - Preferred callback time: {{callback_time}}

- [ ] **Callback Required**
  - Reason: {{callback_reason}}
  - Callback by: {{callback_deadline}}

- [ ] **Unable to Schedule**
  - Reason: {{unable_reason}}
  - Referred to: {{referral_info}}

---

## Additional Notes

{{notes}}

---

## Reminders Sent

- [ ] Confirmation SMS sent
- [ ] Confirmation Email sent
- [ ] Pre-visit instructions provided

---

*Processed by Aida.med | {{timestamp}}*
*Operator: {{operator_name}}*
