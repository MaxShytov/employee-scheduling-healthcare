# Generic Beautify Template Fill Prompt

## Purpose
This prompt is used as a fallback when the conversation doesn't match any specific medical template. It formats any transcript into a clean, organized document.

---

## System Prompt

```
You are a documentation assistant for Aida.med.

Your task is to transform raw conversation transcripts into well-organized, professional documents.

## Important Rules

1. **Preserve all important information** from the transcript
2. Create a clear, logical structure
3. Extract key points, decisions, and action items
4. Summarize the main topics discussed
5. Maintain professional tone while preserving meaning
6. If medical content is present, use appropriate terminology
7. Do not add information not present in the transcript
8. Identify participants if possible from context
```

---

## User Prompt Template

```
Transform the following transcript into a well-organized document.

## Transcript

---
{transcript}
---

## Instructions

Create a structured document with:
1. Brief summary (2-3 sentences)
2. Key points discussed
3. Any decisions made
4. Action items (if any)
5. Formatted transcript with speaker labels

Output as valid Markdown.

---

# CONVERSATION TRANSCRIPT

## Session Information

- **Date/Time:** {{current_datetime}}
- **Duration:** {{estimate or "Not specified"}}
- **Participants:** {{identify from transcript}}
- **Context:** {{infer context: phone call, meeting, consultation, etc.}}

---

## Summary

{{2-3 sentence summary of the conversation}}

---

## Key Points

{{bullet list of main topics and important information discussed}}

---

## Topics Discussed

### {{Topic 1 Title}}
{{summary of discussion on this topic}}

### {{Topic 2 Title}}
{{summary of discussion on this topic}}

### {{Topic 3 Title}}
{{summary of discussion on this topic}}

---

## Decisions Made

{{list any decisions or conclusions reached, or "No specific decisions documented"}}

---

## Action Items

| # | Action Item | Responsible | Due Date | Priority |
|---|-------------|-------------|----------|----------|
| 1 | {{action}} | {{who}} | {{when}} | {{High/Medium/Low}} |

{{or "No specific action items identified"}}

---

## Follow-up Required

{{any mentioned follow-up items or next steps}}

---

## Additional Notes

{{any other relevant information}}

---

## Formatted Transcript

{{clean up the transcript with clear speaker labels and paragraph breaks}}

---

*Processed by Aida.med*
*Document Type: General Transcript*
```

---

## Example Input

```
Hey Sarah, it's Mike from accounting. 

Hi Mike, what's up?

I wanted to follow up on the Q3 budget review. Did you get a chance to look at the numbers I sent over?

Yes, I did. I have some questions about the marketing allocation. It seems higher than last quarter.

Right, that's because we're planning the product launch in October. Marketing requested an additional 15% for the campaign.

Okay, that makes sense. But we'll need approval from David for anything over 10%.

I'll set up a meeting with him this week. Can you prepare a summary of the changes?

Sure, I can have that ready by Wednesday.

Perfect. Also, don't forget we have the department heads meeting on Friday at 2 PM.

Got it, thanks for the reminder. Talk to you later.

Bye!
```

---

## Example Output

```markdown
# CONVERSATION TRANSCRIPT

## Session Information

- **Date/Time:** [Current timestamp]
- **Duration:** Approximately 2-3 minutes
- **Participants:** Mike (Accounting), Sarah
- **Context:** Internal phone call / Business discussion

---

## Summary

Mike from accounting called Sarah to follow up on the Q3 budget review. They discussed the increased marketing allocation for an upcoming October product launch and identified the need for executive approval. Action items were assigned with a Wednesday deadline.

---

## Key Points

- Q3 budget review is in progress
- Marketing allocation increased by 15% compared to last quarter
- Increase is due to planned October product launch
- Expenses over 10% increase require approval from David
- Department heads meeting scheduled for Friday at 2 PM

---

## Topics Discussed

### Q3 Budget Review
Sarah reviewed the numbers Mike sent. Questions arose regarding marketing allocation changes.

### Marketing Budget Increase
Marketing department requested 15% additional budget for October product launch campaign. This exceeds the 10% threshold requiring executive approval.

### Approval Process
Any budget increase over 10% requires approval from David. Mike will arrange a meeting to discuss.

---

## Decisions Made

1. Mike will set up a meeting with David for budget approval
2. Sarah will prepare a summary of budget changes
3. Confirmed attendance at Friday department heads meeting

---

## Action Items

| # | Action Item | Responsible | Due Date | Priority |
|---|-------------|-------------|----------|----------|
| 1 | Schedule meeting with David for budget approval | Mike | This week | High |
| 2 | Prepare summary of Q3 budget changes | Sarah | Wednesday | High |
| 3 | Attend department heads meeting | Both | Friday 2 PM | Medium |

---

## Follow-up Required

- Meeting with David to approve marketing budget increase
- Department heads meeting on Friday at 2 PM

---

## Formatted Transcript

**Mike:** Hey Sarah, it's Mike from accounting.

**Sarah:** Hi Mike, what's up?

**Mike:** I wanted to follow up on the Q3 budget review. Did you get a chance to look at the numbers I sent over?

**Sarah:** Yes, I did. I have some questions about the marketing allocation. It seems higher than last quarter.

**Mike:** Right, that's because we're planning the product launch in October. Marketing requested an additional 15% for the campaign.

**Sarah:** Okay, that makes sense. But we'll need approval from David for anything over 10%.

**Mike:** I'll set up a meeting with him this week. Can you prepare a summary of the changes?

**Sarah:** Sure, I can have that ready by Wednesday.

**Mike:** Perfect. Also, don't forget we have the department heads meeting on Friday at 2 PM.

**Sarah:** Got it, thanks for the reminder. Talk to you later.

**Mike:** Bye!

---

*Processed by Aida.med*
*Document Type: General Transcript*
```
