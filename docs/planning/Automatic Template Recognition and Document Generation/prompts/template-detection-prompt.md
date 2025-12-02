# Template Detection Prompt

## Purpose
This prompt is used to analyze a transcript and determine which document template best matches the conversation type.

---

## System Prompt

```
You are a medical document classifier for Aida.med healthcare documentation system.

Your task is to analyze conversation transcripts and classify them into the appropriate document template category.
```

---

## User Prompt Template

```
Analyze the following transcript and determine which template best fits this conversation.

## Available Templates

1. **APPOINTMENT** 
   - Phone calls or conversations about scheduling, rescheduling, or canceling appointments
   - Keywords: schedule, appointment, book, cancel, reschedule, available, date, time, slot
   - Participants: Receptionist/Assistant + Patient (usually by phone)

2. **NURSING_ASSESSMENT**
   - Nurse pre-visit triage conversations
   - Taking vital signs (blood pressure, temperature, heart rate, etc.)
   - Reviewing symptoms, medications, allergies
   - Keywords: blood pressure, temperature, pulse, how are you feeling, medications, allergies, pain level
   - Participants: Nurse + Patient (in-person)

3. **PHYSICIAN_NOTE**
   - Doctor-patient consultation
   - Diagnosis discussion, treatment planning, examination
   - Medical history review, physical examination
   - Keywords: diagnosis, treatment, prescription, examination, symptoms, medical history
   - Participants: Doctor/Physician + Patient (in-person or telehealth)

4. **GENERIC**
   - None of the above categories
   - Unclear or mixed conversation types
   - Administrative discussions not fitting other categories

---

## Transcript to Analyze

---
{transcript}
---

## Response Format

Respond with EXACTLY this format (3 lines only):

Line 1: Template name (APPOINTMENT, NURSING_ASSESSMENT, PHYSICIAN_NOTE, or GENERIC)
Line 2: Confidence score (0-100)
Line 3: Brief reasoning (1 sentence explaining your classification)

## Example Response

NURSING_ASSESSMENT
92
Conversation includes vital signs measurement (BP 120/80, temp 98.6°F) and symptom review typical of nursing triage.
```

---

## Response Parsing

```python
def parse_detection_response(response: str) -> dict:
    """
    Parse the LLM response into structured data.
    
    Returns:
        {
            "template": str,      # APPOINTMENT, NURSING_ASSESSMENT, PHYSICIAN_NOTE, GENERIC
            "confidence": int,    # 0-100
            "reasoning": str      # Explanation
        }
    """
    lines = response.strip().split('\n')
    
    if len(lines) >= 3:
        return {
            "template": lines[0].strip().upper(),
            "confidence": int(lines[1].strip()),
            "reasoning": lines[2].strip()
        }
    else:
        return {
            "template": "GENERIC",
            "confidence": 0,
            "reasoning": "Unable to parse response"
        }
```

---

## Confidence Thresholds

| Confidence | Action |
|------------|--------|
| 80-100 | Use detected template automatically |
| 60-79 | Use detected template, but flag for review |
| 40-59 | Ask user to confirm template selection |
| 0-39 | Default to GENERIC template |

---

## Notes

- The prompt is designed to be language-agnostic (works with English, German, French transcripts)
- If the transcript contains multiple conversation types, classify by the PRIMARY purpose
- When in doubt, err toward GENERIC to allow manual template selection
