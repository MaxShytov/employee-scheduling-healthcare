# Aida.med — Development Plan
## Stage 1: Automatic Template Recognition and Document Generation

---

## 1. Project Overview

### Current State

```
┌─────────────────────────────────────────────────────────────┐
│                    CURRENT WORKFLOW                         │
├─────────────────────────────────────────────────────────────┤
│  [Start Record] → [Stop Record] → [Transcribe] → [Copy]    │
│       ↓               ↓               ↓            ↓       │
│    Recording       Save to         ChatGPT      Clipboard  │
│                    local disk      Whisper API             │
└─────────────────────────────────────────────────────────────┘
```

### Target State (Stage 1)

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    NEW AUTOMATED WORKFLOW                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [Start] → [Stop] ──automatic──→ [Transcribe] → [Detect Template]      │
│                                        ↓               ↓                │
│                                   Save            LLM Analysis          │
│                                 transcript        of templates          │
│                                        ↓               ↓                │
│                                  [Fill Template] ←─────┘                │
│                                        ↓                                │
│                                 Final Document                          │
│                                  (MD format)                            │
│                                        ↓                                │
│                              [Copy to Clipboard]                        │
│                                        ↓                                │
│                                  Paste into EMR or other Apps (manual)  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Document Templates

Four document templates have been developed for different use cases:

| Template | Use Case | File |
|----------|----------|------|
| **Appointment** | Phone calls for scheduling/rescheduling/canceling appointments | [appointment-template.md](./aida-templates/appointment-template.md) |
| **Nursing Assessment** | Nurse pre-visit triage, vital signs, symptoms review | [nursing-assessment-template.md](./aida-templates/nursing-assessment-template.md) |
| **Physician Note** | Doctor-patient consultation (SOAP format) | [physician-note-template.md](./aida-templates/physician-note-template.md) |
| **Generic Beautify** | Fallback for unrecognized conversation types | [generic-beautify-template.md](./aida-templates/generic-beautify-template.md) |

---

## 3. LLM Prompts

### 3.1 Template Detection

The system first analyzes the transcript to determine the appropriate template:

| Purpose | File |
|---------|------|
| Classify transcript into template category | [template-detection-prompt.md](./aida-prompts/template-detection-prompt.md) |

**Detection Logic:**

```
Transcript → LLM Analysis → Template Name + Confidence Score
                                    ↓
                         ┌──────────┴──────────┐
                         │                     │
                    Confidence ≥80%      Confidence <80%
                         │                     │
                    Auto-proceed         Ask user to confirm
```

### 3.2 Template Fill Prompts

Once the template is identified, a specific prompt fills it with extracted data:

| Template | Fill Prompt |
|----------|-------------|
| Appointment | [appointment-fill-prompt.md](./aida-prompts/appointment-fill-prompt.md) |
| Nursing Assessment | [nursing-assessment-fill-prompt.md](./aida-prompts/nursing-assessment-fill-prompt.md) |
| Physician Note | [physician-note-fill-prompt.md](./aida-prompts/physician-note-fill-prompt.md) |
| Generic Beautify | [generic-beautify-fill-prompt.md](./aida-prompts/generic-beautify-fill-prompt.md) |

---

## 4. Technical Architecture

### 4.1 System Components

```
┌─────────────────────────────────────────────────────────────────┐
│                     DESKTOP APPLICATION                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │    Audio     │  │   Template   │  │     Document         │  │
│  │   Recorder   │  │   Manager    │  │     Generator        │  │
│  └──────┬───────┘  └──────┬───────┘  └──────────┬───────────┘  │
│         │                 │                      │              │
│         ▼                 ▼                      ▼              │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                  Pipeline Controller                     │   │
│  │   [Record] → [STT] → [Detect] → [Fill] → [Save/Copy]    │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
└──────────────────────────────┼──────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                        EXTERNAL APIs                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐              ┌─────────────────┐          │
│  │  OpenAI Whisper │              │  Claude / GPT-4 │          │
│  │  (STT)          │              │  (LLM)          │          │
│  └─────────────────┘              └─────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

### 4.2 File Structure

```
app/
├── main.py                      # Entry point
├── config/
│   ├── settings.py              # API keys, paths
│   └── templates/               # Document templates
│       ├── appointment.md
│       ├── nursing_assessment.md
│       ├── physician_note.md
│       └── generic_beautify.md
├── prompts/                     # LLM prompts
│   ├── template_detection.py
│   ├── appointment_fill.py
│   ├── nursing_fill.py
│   ├── physician_fill.py
│   └── generic_fill.py
├── services/
│   ├── audio_recorder.py        # Audio recording
│   ├── transcription.py         # Whisper API integration
│   ├── template_detector.py     # Template classification
│   ├── document_filler.py       # Template filling
│   └── pipeline.py              # Orchestration
├── ui/
│   ├── main_window.py
│   └── components/
└── storage/
    ├── recordings/              # Audio files
    ├── transcripts/             # Transcriptions
    └── documents/               # Final documents
```

### 4.3 Pipeline Controller

```python
class PipelineController:
    """
    Orchestrates the entire process from recording to final document.
    """
    
    async def process_recording(self, audio_path: str) -> PipelineResult:
        """
        1. Transcribe audio → transcript
        2. Detect template → template_name
        3. Fill template → document
        4. Save all artifacts
        5. Copy to clipboard
        """
        
        # Step 1: Transcription
        self.emit_status("Transcribing audio...")
        transcript = await self.transcription_service.transcribe(audio_path)
        self.save_transcript(transcript)
        
        # Step 2: Template Detection
        self.emit_status("Detecting document type...")
        detection = await self.template_detector.detect(transcript)
        
        # Step 3: Fill Template
        template_name = detection.template_name
        if detection.confidence < 80:
            template_name = await self.prompt_user_confirmation(detection)
        
        self.emit_status(f"Filling template: {template_name}...")
        document = await self.document_filler.fill(
            transcript=transcript,
            template_name=template_name
        )
        
        # Step 4: Save
        doc_path = self.save_document(document)
        
        # Step 5: Copy to clipboard
        self.copy_to_clipboard(document)
        
        self.emit_status("Done!")
        
        return PipelineResult(
            transcript=transcript,
            template_name=template_name,
            confidence=detection.confidence,
            document=document,
            document_path=doc_path
        )
```

---

## 5. Development Plan

### Phase 1: Template Preparation (2-3 days)

| # | Task | Priority | Time |
|---|------|----------|------|
| 1.1 | Finalize Appointment template with client | High | 2h |
| 1.2 | Finalize Nursing Assessment template with client | High | 2h |
| 1.3 | Finalize Physician Note template with client | High | 2h |
| 1.4 | Create Generic Beautify template | Medium | 1h |
| 1.5 | Implement template storage system (JSON/MD) | High | 3h |
| 1.6 | Create test transcripts for each use case | High | 2h |

**Deliverables:**
- 4 finalized templates
- Test dataset (3-5 sample transcripts per template type)

---

### Phase 2: Template Detection (3-4 days)

| # | Task | Priority | Time |
|---|------|----------|------|
| 2.1 | Develop and test detection prompt | High | 4h |
| 2.2 | Implement `TemplateDetector` class | High | 4h |
| 2.3 | Test detection accuracy with sample data | High | 4h |
| 2.4 | Handle edge cases (low confidence, ambiguous) | Medium | 2h |
| 2.5 | Add user confirmation dialog for low confidence | Medium | 2h |

**Deliverables:**
- Working template detection with >90% accuracy
- Confidence-based routing logic

**Key Files:**
- [template-detection-prompt.md](./aida-prompts/template-detection-prompt.md)

---

### Phase 3: Document Filling (4-5 days)

| # | Task | Priority | Time |
|---|------|----------|------|
| 3.1 | Develop fill prompts for each template | High | 6h |
| 3.2 | Implement `DocumentFiller` class | High | 4h |
| 3.3 | Parse and validate LLM responses | High | 4h |
| 3.4 | Handle missing fields gracefully | Medium | 2h |
| 3.5 | Format output as clean Markdown | Medium | 2h |
| 3.6 | Test with various transcript qualities | High | 4h |

**Deliverables:**
- Working document generation for all 4 template types
- Robust error handling

**Key Files:**
- [appointment-fill-prompt.md](./aida-prompts/appointment-fill-prompt.md)
- [nursing-assessment-fill-prompt.md](./aida-prompts/nursing-assessment-fill-prompt.md)
- [physician-note-fill-prompt.md](./aida-prompts/physician-note-fill-prompt.md)
- [generic-beautify-fill-prompt.md](./aida-prompts/generic-beautify-fill-prompt.md)

---

### Phase 4: Pipeline Integration (3-4 days)

| # | Task | Priority | Time |
|---|------|----------|------|
| 4.1 | Create `PipelineController` class | High | 4h |
| 4.2 | Auto-trigger pipeline on Stop Recording | High | 3h |
| 4.3 | Implement progress indicators in UI | Medium | 3h |
| 4.4 | Add error handling and retry logic | High | 4h |
| 4.5 | Save all artifacts (audio, transcript, document) | High | 2h |
| 4.6 | Implement auto-copy to clipboard | Medium | 1h |

**Deliverables:**
- Fully automated pipeline from recording to clipboard
- Progress feedback to user

---

### Phase 5: UI Updates (2-3 days)

| # | Task | Priority | Time |
|---|------|----------|------|
| 5.1 | Add status bar with processing stages | High | 3h |
| 5.2 | Document preview panel | High | 4h |
| 5.3 | Manual template override button | Medium | 2h |
| 5.4 | Processing history view | Medium | 3h |
| 5.5 | Settings page (API keys, preferences) | Low | 2h |

**Deliverables:**
- Updated UI with status feedback
- Document preview before copying

---

### Phase 6: Testing & Polish (3-4 days)

| # | Task | Priority | Time |
|---|------|----------|------|
| 6.1 | End-to-end tests with real recordings | High | 6h |
| 6.2 | Test with different accents/audio quality | High | 4h |
| 6.3 | Optimize prompts based on test results | High | 4h |
| 6.4 | Performance optimization | Medium | 2h |
| 6.5 | User documentation | Medium | 2h |

**Deliverables:**
- Tested, production-ready Stage 1

---

## 6. Timeline

```
Week 1: Phase 1 + Phase 2
        ├── Templates finalization
        └── Template detection implementation

Week 2: Phase 3 + Phase 4
        ├── Document filling
        └── Pipeline integration

Week 3: Phase 5 + Phase 6
        ├── UI updates
        └── Testing & polish

Total: ~3 weeks
```

---

## 7. Success Metrics

| Metric | Target |
|--------|--------|
| Template detection accuracy | >90% |
| Field extraction completeness | >85% |
| End-to-end processing time | <60 seconds |
| User satisfaction (pilot testing) | >4/5 |

---

## 8. Risks and Mitigation

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Poor transcription quality | Medium | High | Test with various microphones, add audio quality tips |
| Incorrect template detection | Medium | Medium | Fallback to Generic, user override option |
| LLM hallucinations | Medium | High | Strict prompts, validation, "Not mentioned" for missing data |
| Slow processing | Low | Medium | Async processing, progress indicators |
| API cost overruns | Low | Medium | Token optimization, caching |

---

## 9. Stage 2 Preview (Server Architecture)

After Stage 1 completion, Stage 2 will add:

### Backend API (FastAPI/Django)
- User authentication
- Secure storage of recordings, transcripts, documents
- Template management

### Database
- PostgreSQL for metadata
- S3/MinIO for file storage

### Admin Panel
- API key management
- Template CRUD operations
- Document browsing/editing/deletion
- User management

### Desktop App Updates
- Server sync
- Offline mode with sync queue
- User login

---

## 10. File Inventory

### Templates
| File | Description |
|------|-------------|
| `aida-templates/appointment-template.md` | Appointment scheduling form |
| `aida-templates/nursing-assessment-template.md` | Nursing pre-visit assessment |
| `aida-templates/physician-note-template.md` | SOAP note format |
| `aida-templates/generic-beautify-template.md` | Generic conversation formatting |

### Prompts
| File | Description |
|------|-------------|
| `aida-prompts/template-detection-prompt.md` | Classify transcript to template |
| `aida-prompts/appointment-fill-prompt.md` | Extract appointment data |
| `aida-prompts/nursing-assessment-fill-prompt.md` | Extract nursing assessment data |
| `aida-prompts/physician-note-fill-prompt.md` | Extract physician encounter data |
| `aida-prompts/generic-beautify-fill-prompt.md` | Format generic conversations |

---

## 11. Immediate Next Steps

- [ ] Review and approve templates with clinic stakeholders
- [ ] Collect sample audio recordings for each use case
- [ ] Set up development environment
- [ ] Begin Phase 1 implementation

---

*Aida.med Development Plan v1.0*
*Trident Software Sàrl*
