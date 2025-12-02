# Appointment Management System - Implementation Plan

**Project:** Aida.med - Dental Clinic Appointment Automation  
**Client:** Dr. Hussein Abra  
**Tech Stack:** Flutter (Frontend/Mobile) + Django (Backend)  
**Date:** December 2024  
**Version:** 1.0

---

## Table of Contents

1. [System Overview](#1-system-overview)
2. [General Architecture](#2-general-architecture)
3. [Phase 1: WhatsApp Bot](#3-phase-1-whatsapp-bot)
4. [Phase 2: Practice Management Integration](#4-phase-2-practice-management-integration)
5. [Phase 3: Email Automation](#5-phase-3-email-automation)
6. [Phase 4: Voice Bot](#6-phase-4-voice-bot)
7. [Infrastructure & DevOps](#7-infrastructure--devops)
8. [Timeline & Milestones](#8-timeline--milestones)

---

## 1. System Overview

### 1.1 Business Requirements

**Primary Goal:** Automate appointment booking across multiple channels (WhatsApp, Email, Voice)

**Key Features:**
- 24/7 availability for appointment requests
- Multi-language support (French, English)
- New patient registration
- Existing patient recognition
- Intelligent scheduling with doctor availability
- Google Calendar integration
- Automated reminders and confirmations
- Pre-appointment instructions

**Daily Volume:**
- 15-20 phone calls
- 15-20 emails
- 10-12 WhatsApp chats
- **Total: ~45-50 interactions/day**

### 1.2 Success Criteria

- ✅ Response time < 2 minutes (vs 24-hour risk window)
- ✅ 90%+ successful automated bookings without human intervention
- ✅ Zero lost appointments due to system errors
- ✅ 50%+ reduction in staff time spent on appointment management
- ✅ Support for French and English languages
- ✅ Integration with existing practice management systems

---

## 2. General Architecture

### 2.1 High-Level Architecture Diagram

```
┌────────────────────────────────────────────────────────────────┐
│                        CLIENT CHANNELS                         │
├──────────────┬──────────────┬──────────────┬───────────────────┤
│   WhatsApp   │    Email     │  Voice/Phone │  Admin Dashboard  │
│   Business   │    Server    │  ???(Twilio) │    (Flutter Web)  │
│      API     │   (IMAP)     │              │                   │
└──────┬───────┴──────┬───────┴──────┬───────┴──────┬────────────┘
       │              │              │              │
       └──────────────┴──────────────┴──────────────┘
                      │
       ┌──────────────▼──────────────┐
       │     API Gateway (Nginx)     │
       └──────────────┬──────────────┘
                      │
       ┌──────────────▼──────────────────────────────┐
       │         Django REST Framework               │
       │                                             │
       │  ┌──────────────────────────────────────┐   │
       │  │    Appointment Management Service    │   │
       │  │  - Booking Logic                     │   │
       │  │  - Availability Checker              │   │
       │  │  - Patient Identifier                │   │
       │  └──────────────────────────────────────┘   │
       │                                             │
       │  ┌──────────────────────────────────────┐   │
       │  │    Conversation AI Service           │   │
       │  │  - Claude/GPT Integration            │   │
       │  │  - Multi-language NLU                │   │
       │  │  - Context Management                │   │
       │  └──────────────────────────────────────┘   │
       │                                             │
       │  ┌──────────────────────────────────────┐   │
       │  │    Channel Adapters                  │   │
       │  │  - WhatsApp Handler                  │   │
       │  │  - Email Handler                     │   │
       │  │  - Voice Handler                     │   │
       │  └──────────────────────────────────────┘   │
       │                                             │
       │  ┌──────────────────────────────────────┐   │
       │  │    Integration Service               │   │
       │  │  - Dentagest API Client              │   │
       │  │  - Zawin API Client                  │   │
       │  │  - Google Calendar API               │   │
       │  └──────────────────────────────────────┘   │
       │                                             │
       │  ┌──────────────────────────────────────┐   │
       │  │    Background Tasks (Celery)         │   │
       │  │  - Reminders                         │   │
       │  │  - Follow-ups                        │   │
       │  │  - Data Sync                         │   │
       │  └──────────────────────────────────────┘   │
       └──────────────┬──────────────────────────────┘
                      │
       ┌──────────────▼──────────────┐
       │      PostgreSQL Database    │
       │  - Patients                 │
       │  - Appointments             │
       │  - Conversations            │
       │  - Clinic Configurations    │
       └──────────────┬──────────────┘
                      │
       ┌──────────────▼──────────────┐
       │      Redis Cache/Queue      │
       │  - Session Management       │
       │  - Celery Message Broker    │
       └─────────────────────────────┘

┌────────────────────────────────────────────────────────────────┐
│                    EXTERNAL INTEGRATIONS                       │
├──────────────┬──────────────┬──────────────┬───────────────────┤
│   Dentagest  │    Zawin     │   Google     │    AI Services    │
│     API      │     API      │   Calendar   │  (Claude/OpenAI)  │
└──────────────┴──────────────┴──────────────┴───────────────────┘
```

### 2.2 Technology Stack

#### Backend (Django)
```python
# Core Framework
Django 5.0+
Django REST Framework 3.14+
Django Channels (WebSockets for real-time)

# Database
PostgreSQL 15+
Redis 7+

# Task Queue
Celery 5.3+
Redis (as message broker)

# API Integrations
requests 2.31+
google-api-python-client (Google Calendar)
twilio (Voice/SMS) ???
openai / anthropic (AI/LLM)

# NLP & Language
langdetect (language detection)
deep-translator (if needed)

# Authentication & Security
djangorestframework-simplejwt
django-cors-headers
cryptography

# Utilities
python-decouple (config)
django-environ
celery-beat (scheduled tasks)
```

#### Frontend (Flutter)
```yaml
# Admin Dashboard / Monitoring
dependencies:
  flutter: sdk
  http: ^1.1.0
  provider: ^6.1.0
  shared_preferences: ^2.2.0
  
  # UI
  material_design_icons_flutter: ^7.0.0
  flutter_svg: ^2.0.0
  
  # Data visualization
  fl_chart: ^0.65.0
  
  # Calendar
  table_calendar: ^3.0.9
  
  # State management
  riverpod: ^2.4.0
```

#### Infrastructure
```
- Docker & Docker Compose
- Nginx (reverse proxy)
- Let's Encrypt (SSL)
- AWS/DigitalOcean (hosting) - Infomaniak
- GitHub Actions (CI/CD)
```

### 2.3 Database Schema (PostgreSQL)

```sql
-- Clinics
CREATE TABLE clinics ( exist
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255),
    phone VARCHAR(50),
    address TEXT,
    practice_system VARCHAR(50), -- 'dentagest', 'zawin'
    api_credentials JSONB,
    timezone VARCHAR(50) DEFAULT 'Europe/Zurich',
    languages TEXT[] DEFAULT ARRAY['fr', 'en'],
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Dentists
CREATE TABLE dentists (exist
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    clinic_id UUID REFERENCES clinics(id),
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255),
    phone VARCHAR(50),
    specialization VARCHAR(100),
    google_calendar_id VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Patients
CREATE TABLE patients ( exist
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    clinic_id UUID REFERENCES clinics(id),
    external_id VARCHAR(100), -- ID from Dentagest/Zawin
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(255),
    phone VARCHAR(50),
    date_of_birth DATE,
    preferred_language VARCHAR(5) DEFAULT 'fr',
    assigned_dentist_id UUID REFERENCES dentists(id),
    is_new_patient BOOLEAN DEFAULT TRUE,
    last_visit_date DATE,
    medical_notes TEXT,
    registration_data JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    
    UNIQUE(clinic_id, external_id)
);

-- Appointments
CREATE TABLE appointments ( ???exist???
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    clinic_id UUID REFERENCES clinics(id),
    patient_id UUID REFERENCES patients(id),
    dentist_id UUID REFERENCES dentists(id),
    appointment_type VARCHAR(50), -- 'consultation', 'surgery', 'checkup'
    scheduled_at TIMESTAMP NOT NULL,
    duration_minutes INTEGER DEFAULT 30,
    status VARCHAR(50) DEFAULT 'scheduled', -- 'scheduled', 'confirmed', 'completed', 'cancelled', 'no_show'
    is_emergency BOOLEAN DEFAULT FALSE,
    is_child BOOLEAN DEFAULT FALSE,
    complaint TEXT,
    has_fever BOOLEAN,
    google_calendar_event_id VARCHAR(255),
    external_id VARCHAR(100), -- ID from Dentagest/Zawin
    notes TEXT,
    created_by VARCHAR(50), -- 'whatsapp', 'email', 'voice', 'manual'
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    
    INDEX idx_scheduled_at (scheduled_at),
    INDEX idx_patient_id (patient_id),
    INDEX idx_dentist_id (dentist_id),
    INDEX idx_status (status)
);

-- Conversations (for tracking multi-turn interactions)
CREATE TABLE conversations ( 
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    clinic_id UUID REFERENCES clinics(id),
    patient_id UUID REFERENCES patients(id) NULL,
    channel VARCHAR(50) NOT NULL, -- 'whatsapp', 'email', 'voice'
    channel_identifier VARCHAR(255), -- phone number, email address, call SID
    language VARCHAR(5) DEFAULT 'fr',
    status VARCHAR(50) DEFAULT 'active', -- 'active', 'completed', 'abandoned'
    context JSONB, -- conversation state
    appointment_id UUID REFERENCES appointments(id) NULL,
    started_at TIMESTAMP DEFAULT NOW(),
    last_message_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);

-- Messages (conversation history)
CREATE TABLE messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID REFERENCES conversations(id),
    role VARCHAR(50) NOT NULL, -- 'user', 'assistant', 'system'
    content TEXT NOT NULL,
    metadata JSONB, -- audio URL, attachments, etc.
    created_at TIMESTAMP DEFAULT NOW(),
    
    INDEX idx_conversation_id (conversation_id)
);

-- Reminders
CREATE TABLE reminders (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    appointment_id UUID REFERENCES appointments(id),
    reminder_type VARCHAR(50), -- 'confirmation', 'reminder', 'pre_appointment_instruction'
    scheduled_for TIMESTAMP NOT NULL,
    channel VARCHAR(50), -- 'sms', 'whatsapp', 'email', 'call'
    status VARCHAR(50) DEFAULT 'pending', -- 'pending', 'sent', 'failed'
    message_template TEXT,
    sent_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    
    INDEX idx_scheduled_for (scheduled_for),
    INDEX idx_status (status)
);

-- Availability Rules (for each dentist)
CREATE TABLE availability_rules (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    dentist_id UUID REFERENCES dentists(id),
    day_of_week INTEGER, -- 0=Monday, 6=Sunday
    start_time TIME,
    end_time TIME,
    slot_duration_minutes INTEGER DEFAULT 30,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Exceptions (holidays, time off)
CREATE TABLE availability_exceptions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    dentist_id UUID REFERENCES dentists(id),
    date DATE NOT NULL,
    is_available BOOLEAN DEFAULT FALSE,
    reason VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW()
);

-- System Configuration
CREATE TABLE system_config (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    clinic_id UUID REFERENCES clinics(id),
    key VARCHAR(100) NOT NULL,
    value JSONB NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    
    UNIQUE(clinic_id, key)
);
```

### 2.4 Core Django Apps Structure

```
aida_appointment/
├── manage.py
├── config/
│   ├── __init__.py
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── apps/
│   ├── core/
│   │   ├── models.py          # Clinic, Dentist, Patient
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── admin.py
│   │
│   ├── appointments/
│   │   ├── models.py          # Appointment, AvailabilityRule
│   │   ├── services.py        # Booking logic, availability checker
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── tasks.py           # Celery tasks for reminders
│   │
│   ├── conversations/
│   │   ├── models.py          # Conversation, Message
│   │   ├── services.py        # AI conversation handler
│   │   ├── serializers.py
│   │   └── views.py
│   │
│   ├── integrations/
│   │   ├── dentagest/
│   │   │   ├── client.py      # API client
│   │   │   └── sync.py        # Data sync logic
│   │   ├── zawin/
│   │   │   ├── client.py
│   │   │   └── sync.py
│   │   ├── google_calendar/
│   │   │   ├── client.py
│   │   │   └── sync.py
│   │   └── ai_providers/
│   │       ├── claude.py
│   │       └── openai.py
│   │
│   ├── channels/
│   │   ├── whatsapp/
│   │   │   ├── webhook.py     # WhatsApp webhook handler
│   │   │   ├── sender.py      # Send messages
│   │   │   └── urls.py
│   │   ├── email/
│   │   │   ├── receiver.py    # IMAP email fetcher
│   │   │   ├── sender.py
│   │   │   └── parser.py
│   │   └── voice/
│   │       ├── twilio_webhook.py
│   │       ├── call_handler.py
│   │       └── urls.py
│   │
│   └── analytics/
│       ├── models.py          # Metrics, logs
│       ├── views.py
│       └── tasks.py
│
├── requirements/
│   ├── base.txt
│   ├── development.txt
│   └── production.txt
│
└── docker-compose.yml
```

---

## 3. Phase 1: WhatsApp Bot

### 3.1 Overview

**Goal:** Implement automated appointment booking via WhatsApp Business API

**Timeline:** 3-4 weeks

**Priority:** HIGH (Dr. Abra's #1 request)

### 3.2 WhatsApp Business API Setup

#### Option 1: Meta Business API (Official)
```python
# Requires:
# - Meta Business Account
# - Verified business
# - WhatsApp Business API access
# - Phone number registration

# Pros:
# - Official support
# - Rich features
# - Better reliability

# Cons:
# - Complex setup
# - Approval process
# - Cost (conversation-based pricing)
```

#### Option 2: Twilio WhatsApp API (Recommended for MVP)
```python
# Simpler setup, faster to market
# Twilio provides WhatsApp Business API access

pip install twilio

# config/settings.py
TWILIO_ACCOUNT_SID = env('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = env('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_NUMBER = env('TWILIO_WHATSAPP_NUMBER')  # e.g., 'whatsapp:+14155238886'
```

### 3.3 WhatsApp Webhook Implementation

```python
# apps/channels/whatsapp/webhook.py

from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from rest_framework import status
import json
from .services import WhatsAppMessageHandler
from apps.conversations.services import ConversationOrchestrator

@csrf_exempt
@require_POST
def whatsapp_webhook(request):
    """
    Webhook endpoint for incoming WhatsApp messages
    """
    try:
        data = json.loads(request.body)
        
        # Extract message data
        from_number = data.get('From')  # Format: 'whatsapp:+41791234567'
        message_body = data.get('Body')
        message_sid = data.get('MessageSid')
        
        # Process message asynchronously
        handler = WhatsAppMessageHandler()
        response = handler.process_message(
            from_number=from_number,
            message_body=message_body,
            message_sid=message_sid
        )
        
        return JsonResponse({
            'status': 'received',
            'message_sid': message_sid
        })
        
    except Exception as e:
        print(f"WhatsApp webhook error: {e}")
        return JsonResponse({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@csrf_exempt
def whatsapp_status_callback(request):
    """
    Callback for message delivery status
    """
    data = json.loads(request.body)
    message_sid = data.get('MessageSid')
    message_status = data.get('MessageStatus')  # sent, delivered, read, failed
    
    # Update message status in database
    # ... implementation
    
    return HttpResponse(status=200)
```

```python
# apps/channels/whatsapp/services.py

from twilio.rest import Client
from django.conf import settings
from apps.conversations.services import ConversationOrchestrator
from apps.conversations.models import Conversation, Message

class WhatsAppMessageHandler:
    def __init__(self):
        self.client = Client(
            settings.TWILIO_ACCOUNT_SID,
            settings.TWILIO_AUTH_TOKEN
        )
        self.whatsapp_number = settings.TWILIO_WHATSAPP_NUMBER
        self.orchestrator = ConversationOrchestrator()
    
    def process_message(self, from_number: str, message_body: str, message_sid: str):
        """
        Process incoming WhatsApp message
        """
        # Get or create conversation
        conversation = self._get_or_create_conversation(from_number)
        
        # Save user message
        Message.objects.create(
            conversation=conversation,
            role='user',
            content=message_body,
            metadata={'message_sid': message_sid}
        )
        
        # Generate AI response
        response = self.orchestrator.generate_response(
            conversation=conversation,
            user_message=message_body
        )
        
        # Send response via WhatsApp
        self.send_message(
            to_number=from_number,
            message=response
        )
        
        # Save assistant message
        Message.objects.create(
            conversation=conversation,
            role='assistant',
            content=response
        )
        
        return response
    
    def send_message(self, to_number: str, message: str):
        """
        Send WhatsApp message via Twilio
        """
        try:
            message = self.client.messages.create(
                from_=self.whatsapp_number,
                body=message,
                to=to_number
            )
            return message.sid
        except Exception as e:
            print(f"Error sending WhatsApp message: {e}")
            raise
    
    def send_template_message(self, to_number: str, template_name: str, variables: dict):
        """
        Send WhatsApp template message (for notifications)
        Templates must be pre-approved by WhatsApp
        """
        # Implementation depends on whether using Meta API or Twilio
        pass
    
    def _get_or_create_conversation(self, from_number: str):
        """
        Get existing active conversation or create new one
        """
        conversation = Conversation.objects.filter(
            channel='whatsapp',
            channel_identifier=from_number,
            status='active'
        ).first()
        
        if not conversation:
            conversation = Conversation.objects.create(
                channel='whatsapp',
                channel_identifier=from_number,
                status='active'
            )
        
        return conversation
```

### 3.4 Conversation AI Service

```python
# apps/conversations/services.py

from anthropic import Anthropic
from django.conf import settings
from apps.core.models import Patient
from apps.appointments.services import AppointmentService
import json

class ConversationOrchestrator:
    """
    Manages AI conversations for appointment booking
    """
    
    def __init__(self):
        self.anthropic = Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        self.appointment_service = AppointmentService()
    
    def generate_response(self, conversation, user_message: str) -> str:
        """
        Generate AI response based on conversation context
        """
        # Build conversation history
        messages = self._build_message_history(conversation)
        
        # Add user message
        messages.append({
            "role": "user",
            "content": user_message
        })
        
        # Build system prompt
        system_prompt = self._build_system_prompt(conversation)
        
        # Call Claude API
        response = self.anthropic.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            system=system_prompt,
            messages=messages
        )
        
        assistant_message = response.content[0].text
        
        # Check if appointment should be created
        self._check_and_create_appointment(conversation, assistant_message)
        
        return assistant_message
    
    def _build_system_prompt(self, conversation) -> str:
        """
        Build system prompt with context and instructions
        """
        language = conversation.language or 'fr'
        
        if language == 'fr':
            prompt = """Tu es un assistant virtuel pour une clinique dentaire en Suisse.
Ton rôle est d'aider les patients à prendre rendez-vous.

INSTRUCTIONS:
1. Sois poli, professionnel et empathique
2. Pose les questions suivantes pour tous les patients:
   - Est-ce pour un enfant ou un adulte?
   - Quand avez-vous consulté un dentiste pour la dernière fois?
   - Quel est le problème? Qu'est-ce qui vous fait mal?
   - Depuis combien de temps?
   - Avez-vous de la fièvre?

3. Pour les NOUVEAUX patients, demande aussi:
   - Nom et prénom
   - Date de naissance
   - Numéro de téléphone
   - Email

4. Propose des créneaux disponibles
5. Confirme le rendez-vous clairement

IMPORTANT:
- Réponds toujours en français
- Si c'est urgent, propose un rendez-vous dans les 24 heures
- Sois concis mais chaleureux
- Ne donne pas de conseils médicaux

Informations disponibles:
{context}
"""
        else:  # English
            prompt = """You are a virtual assistant for a dental clinic in Switzerland.
Your role is to help patients book appointments.

INSTRUCTIONS:
1. Be polite, professional and empathetic
2. Ask these questions for all patients:
   - Is this for a child or adult?
   - When did you last see a dentist?
   - What's the problem? What hurts?
   - How long has this been happening?
   - Do you have a fever?

3. For NEW patients, also ask:
   - First and last name
   - Date of birth
   - Phone number
   - Email

4. Offer available time slots
5. Confirm appointment clearly

IMPORTANT:
- Always respond in English
- If urgent, offer appointment within 24 hours
- Be concise but warm
- Don't give medical advice

Available information:
{context}
"""
        
        # Add dynamic context
        context_data = self._get_conversation_context(conversation)
        prompt = prompt.format(context=json.dumps(context_data, indent=2))
        
        return prompt
    
    def _build_message_history(self, conversation) -> list:
        """
        Build message history for Claude API
        """
        messages = []
        for msg in conversation.messages.order_by('created_at'):
            if msg.role in ['user', 'assistant']:
                messages.append({
                    "role": msg.role,
                    "content": msg.content
                })
        return messages
    
    def _get_conversation_context(self, conversation) -> dict:
        """
        Get relevant context for the conversation
        """
        context = {
            'conversation_id': str(conversation.id),
            'channel': conversation.channel,
        }
        
        # If patient identified
        if conversation.patient_id:
            patient = conversation.patient
            context['patient'] = {
                'name': f"{patient.first_name} {patient.last_name}",
                'last_visit': str(patient.last_visit_date) if patient.last_visit_date else None,
                'assigned_dentist': patient.assigned_dentist.first_name if patient.assigned_dentist else None,
                'is_new': patient.is_new_patient
            }
        
        # Available slots (simplified for prompt)
        available_slots = self.appointment_service.get_available_slots(
            clinic_id=conversation.clinic_id,
            days_ahead=7
        )
        context['available_slots'] = available_slots[:10]  # First 10 slots
        
        return context
    
    def _check_and_create_appointment(self, conversation, assistant_message: str):
        """
        Check if appointment should be created based on conversation state
        This is simplified - in production, use structured output from Claude
        """
        # TODO: Implement appointment creation logic
        # This should parse the conversation context and create appointment
        # when all required information is collected
        pass
```

### 3.5 Appointment Booking Logic

```python
# apps/appointments/services.py

from datetime import datetime, timedelta
from django.db.models import Q
from apps.appointments.models import Appointment, AvailabilityRule
from apps.core.models import Dentist, Patient
from typing import List, Dict, Optional
import uuid

class AppointmentService:
    """
    Core business logic for appointment management
    """
    
    def get_available_slots(
        self,
        clinic_id: uuid.UUID,
        dentist_id: Optional[uuid.UUID] = None,
        days_ahead: int = 14,
        duration_minutes: int = 30
    ) -> List[Dict]:
        """
        Get available appointment slots
        """
        available_slots = []
        start_date = datetime.now().date()
        
        # Get dentists
        if dentist_id:
            dentists = Dentist.objects.filter(id=dentist_id, is_active=True)
        else:
            dentists = Dentist.objects.filter(clinic_id=clinic_id, is_active=True)
        
        for day_offset in range(days_ahead):
            current_date = start_date + timedelta(days=day_offset)
            day_of_week = current_date.weekday()
            
            for dentist in dentists:
                # Get availability rules for this dentist and day
                rules = AvailabilityRule.objects.filter(
                    dentist=dentist,
                    day_of_week=day_of_week,
                    is_active=True
                )
                
                for rule in rules:
                    # Generate time slots
                    slots = self._generate_time_slots(
                        current_date,
                        rule.start_time,
                        rule.end_time,
                        duration_minutes
                    )
                    
                    # Filter out booked slots
                    for slot_time in slots:
                        if self._is_slot_available(dentist.id, slot_time):
                            available_slots.append({
                                'dentist_id': str(dentist.id),
                                'dentist_name': f"{dentist.first_name} {dentist.last_name}",
                                'datetime': slot_time.isoformat(),
                                'date': slot_time.date().isoformat(),
                                'time': slot_time.time().strftime('%H:%M'),
                                'duration_minutes': duration_minutes
                            })
        
        return available_slots
    
    def _generate_time_slots(
        self,
        date,
        start_time,
        end_time,
        duration_minutes: int
    ) -> List[datetime]:
        """
        Generate time slots for a given day
        """
        slots = []
        current_time = datetime.combine(date, start_time)
        end_datetime = datetime.combine(date, end_time)
        
        while current_time + timedelta(minutes=duration_minutes) <= end_datetime:
            slots.append(current_time)
            current_time += timedelta(minutes=duration_minutes)
        
        return slots
    
    def _is_slot_available(self, dentist_id: uuid.UUID, slot_time: datetime) -> bool:
        """
        Check if a specific time slot is available
        """
        # Check for existing appointments
        existing = Appointment.objects.filter(
            dentist_id=dentist_id,
            scheduled_at=slot_time,
            status__in=['scheduled', 'confirmed']
        ).exists()
        
        return not existing
    
    def create_appointment(
        self,
        clinic_id: uuid.UUID,
        patient_id: uuid.UUID,
        dentist_id: uuid.UUID,
        scheduled_at: datetime,
        appointment_type: str,
        is_emergency: bool = False,
        is_child: bool = False,
        complaint: str = None,
        has_fever: bool = None,
        created_by: str = 'system'
    ) -> Appointment:
        """
        Create new appointment
        """
        # Validate slot availability
        if not self._is_slot_available(dentist_id, scheduled_at):
            raise ValueError("This time slot is no longer available")
        
        # Create appointment
        appointment = Appointment.objects.create(
            clinic_id=clinic_id,
            patient_id=patient_id,
            dentist_id=dentist_id,
            scheduled_at=scheduled_at,
            appointment_type=appointment_type,
            is_emergency=is_emergency,
            is_child=is_child,
            complaint=complaint,
            has_fever=has_fever,
            status='scheduled',
            created_by=created_by
        )
        
        # Sync with Google Calendar
        self._sync_to_google_calendar(appointment)
        
        # Create reminder tasks
        self._schedule_reminders(appointment)
        
        return appointment
    
    def _sync_to_google_calendar(self, appointment: Appointment):
        """
        Sync appointment to Google Calendar
        """
        from apps.integrations.google_calendar.client import GoogleCalendarClient
        
        calendar_client = GoogleCalendarClient()
        event = calendar_client.create_event(
            calendar_id=appointment.dentist.google_calendar_id,
            summary=f"Appointment: {appointment.patient.first_name} {appointment.patient.last_name}",
            start_time=appointment.scheduled_at,
            duration_minutes=appointment.duration_minutes,
            description=appointment.complaint or "",
        )
        
        appointment.google_calendar_event_id = event['id']
        appointment.save()
    
    def _schedule_reminders(self, appointment: Appointment):
        """
        Schedule reminder notifications
        """
        from apps.appointments.tasks import send_appointment_reminder
        from apps.appointments.models import Reminder
        
        # Reminder 24 hours before
        reminder_time = appointment.scheduled_at - timedelta(hours=24)
        
        Reminder.objects.create(
            appointment=appointment,
            reminder_type='reminder',
            scheduled_for=reminder_time,
            channel='whatsapp',
            message_template='appointment_reminder_24h'
        )
        
        # Schedule Celery task
        send_appointment_reminder.apply_async(
            args=[str(appointment.id)],
            eta=reminder_time
        )
```

### 3.6 Celery Tasks for Background Jobs

```python
# apps/appointments/tasks.py

from celery import shared_task
from apps.appointments.models import Appointment, Reminder
from apps.channels.whatsapp.services import WhatsAppMessageHandler
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)

@shared_task
def send_appointment_reminder(appointment_id: str):
    """
    Send appointment reminder to patient
    """
    try:
        appointment = Appointment.objects.get(id=appointment_id)
        
        # Build reminder message
        if appointment.patient.preferred_language == 'fr':
            message = f"""
Bonjour {appointment.patient.first_name},

Rappel: Vous avez un rendez-vous demain à {appointment.scheduled_at.strftime('%H:%M')} avec Dr. {appointment.dentist.last_name}.

📍 Clinique: {appointment.clinic.name}
📅 Date: {appointment.scheduled_at.strftime('%d/%m/%Y')}
🕐 Heure: {appointment.scheduled_at.strftime('%H:%M')}

Pour annuler ou reporter, répondez à ce message.

À bientôt!
"""
        else:
            message = f"""
Hello {appointment.patient.first_name},

Reminder: You have an appointment tomorrow at {appointment.scheduled_at.strftime('%H:%M')} with Dr. {appointment.dentist.last_name}.

📍 Clinic: {appointment.clinic.name}
📅 Date: {appointment.scheduled_at.strftime('%d/%m/%Y')}
🕐 Time: {appointment.scheduled_at.strftime('%H:%M')}

To cancel or reschedule, reply to this message.

See you soon!
"""
        
        # Send via WhatsApp
        whatsapp = WhatsAppMessageHandler()
        whatsapp.send_message(
            to_number=f"whatsapp:{appointment.patient.phone}",
            message=message
        )
        
        # Update reminder status
        Reminder.objects.filter(
            appointment=appointment,
            reminder_type='reminder'
        ).update(
            status='sent',
            sent_at=timezone.now()
        )
        
        logger.info(f"Reminder sent for appointment {appointment_id}")
        
    except Exception as e:
        logger.error(f"Error sending reminder: {e}")
        raise

@shared_task
def sync_appointments_from_practice_system():
    """
    Periodically sync appointments from Dentagest/Zawin
    """
    # Implementation depends on API availability
    pass

@shared_task
def cleanup_old_conversations():
    """
    Archive or delete old completed conversations
    """
    from apps.conversations.models import Conversation
    from datetime import timedelta
    
    cutoff_date = timezone.now() - timedelta(days=30)
    
    Conversation.objects.filter(
        status='completed',
        completed_at__lt=cutoff_date
    ).delete()
```

### 3.7 Testing & Deployment Checklist

**Pre-launch Testing:**
- [ ] WhatsApp webhook receives messages correctly
- [ ] Conversation flow handles multiple languages (FR/EN)
- [ ] Patient identification works for existing patients
- [ ] New patient registration collects all required data
- [ ] Available slots are calculated correctly
- [ ] Appointments are created in database
- [ ] Google Calendar sync works
- [ ] Reminders are sent on schedule
- [ ] Error handling for failed messages
- [ ] Load testing with concurrent conversations

**Deployment Steps:**
1. Set up Twilio WhatsApp Business account
2. Configure webhook URLs
3. Deploy Django backend to production
4. Set up Celery workers for background tasks
5. Configure Redis for caching and message queue
6. Test with real WhatsApp numbers
7. Monitor logs and error rates

**Monitoring:**
- Conversation success rate
- Average response time
- Message delivery rate
- Appointment creation rate
- Error logs

---

## 4. Phase 2: Practice Management Integration

### 4.1 Overview

**Goal:** Integrate with Dentagest and Zawin practice management systems

**Timeline:** 2-3 weeks

**Challenges:** API availability unknown - need to investigate

### 4.2 API Research Phase

**Action Items:**
1. Contact Dentagest support for API documentation
2. Contact Zawin support for API documentation
3. Evaluate API capabilities:
   - Patient data access
   - Appointment CRUD operations
   - Authentication methods
   - Rate limits
   - Webhooks availability

**Fallback Options if No API:**
1. **CSV/Excel Export/Import** - Manual or scheduled file sync
2. **Database Direct Access** - If systems allow (risky)
3. **Screen Scraping** - Last resort, brittle
4. **Manual Entry** - Temporary solution during pilot

### 4.3 Dentagest Integration (Template)

```python
# apps/integrations/dentagest/client.py

import requests
from typing import Optional, List, Dict
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

class DentagestClient:
    """
    API client for Dentagest practice management system
    
    NOTE: This is a template. Actual implementation depends on
    Dentagest API documentation which needs to be obtained.
    """
    
    BASE_URL = "https://api.dentagest.ch/v1"  # Hypothetical
    
    def __init__(self, api_key: str = None, clinic_id: str = None):
        self.api_key = api_key or settings.DENTAGEST_API_KEY
        self.clinic_id = clinic_id
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        })
    
    def get_patient(self, patient_id: str) -> Optional[Dict]:
        """
        Retrieve patient information
        """
        try:
            response = self.session.get(
                f"{self.BASE_URL}/patients/{patient_id}"
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching patient from Dentagest: {e}")
            return None
    
    def search_patient(
        self,
        first_name: str = None,
        last_name: str = None,
        phone: str = None,
        email: str = None
    ) -> List[Dict]:
        """
        Search for patients by various criteria
        """
        params = {}
        if first_name:
            params['first_name'] = first_name
        if last_name:
            params['last_name'] = last_name
        if phone:
            params['phone'] = phone
        if email:
            params['email'] = email
        
        try:
            response = self.session.get(
                f"{self.BASE_URL}/patients/search",
                params=params
            )
            response.raise_for_status()
            return response.json().get('results', [])
        except requests.exceptions.RequestException as e:
            logger.error(f"Error searching patients in Dentagest: {e}")
            return []
    
    def create_patient(self, patient_data: Dict) -> Optional[Dict]:
        """
        Create new patient in Dentagest
        """
        try:
            response = self.session.post(
                f"{self.BASE_URL}/patients",
                json=patient_data
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error creating patient in Dentagest: {e}")
            return None
    
    def get_appointments(
        self,
        start_date: str = None,
        end_date: str = None,
        patient_id: str = None
    ) -> List[Dict]:
        """
        Retrieve appointments
        """
        params = {
            'clinic_id': self.clinic_id
        }
        if start_date:
            params['start_date'] = start_date
        if end_date:
            params['end_date'] = end_date
        if patient_id:
            params['patient_id'] = patient_id
        
        try:
            response = self.session.get(
                f"{self.BASE_URL}/appointments",
                params=params
            )
            response.raise_for_status()
            return response.json().get('appointments', [])
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching appointments from Dentagest: {e}")
            return []
    
    def create_appointment(self, appointment_data: Dict) -> Optional[Dict]:
        """
        Create new appointment in Dentagest
        """
        try:
            response = self.session.post(
                f"{self.BASE_URL}/appointments",
                json=appointment_data
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error creating appointment in Dentagest: {e}")
            return None
    
    def update_appointment(
        self,
        appointment_id: str,
        appointment_data: Dict
    ) -> Optional[Dict]:
        """
        Update existing appointment
        """
        try:
            response = self.session.patch(
                f"{self.BASE_URL}/appointments/{appointment_id}",
                json=appointment_data
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error updating appointment in Dentagest: {e}")
            return None
    
    def delete_appointment(self, appointment_id: str) -> bool:
        """
        Cancel/delete appointment
        """
        try:
            response = self.session.delete(
                f"{self.BASE_URL}/appointments/{appointment_id}"
            )
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            logger.error(f"Error deleting appointment in Dentagest: {e}")
            return False
```

```python
# apps/integrations/dentagest/sync.py

from apps.integrations.dentagest.client import DentagestClient
from apps.core.models import Patient, Clinic
from apps.appointments.models import Appointment
from typing import Dict
import logging

logger = logging.getLogger(__name__)

class DentagestSyncService:
    """
    Synchronization service between Aida and Dentagest
    """
    
    def __init__(self, clinic_id: str):
        self.clinic = Clinic.objects.get(id=clinic_id)
        api_key = self.clinic.api_credentials.get('dentagest_api_key')
        self.client = DentagestClient(api_key=api_key)
    
    def sync_patient_to_dentagest(self, patient: Patient) -> bool:
        """
        Sync Aida patient to Dentagest
        """
        if patient.external_id:
            # Update existing patient
            patient_data = self._build_patient_data(patient)
            result = self.client.update_patient(
                patient_id=patient.external_id,
                patient_data=patient_data
            )
        else:
            # Create new patient
            patient_data = self._build_patient_data(patient)
            result = self.client.create_patient(patient_data)
            
            if result:
                patient.external_id = result['id']
                patient.save()
        
        return result is not None
    
    def sync_appointment_to_dentagest(self, appointment: Appointment) -> bool:
        """
        Sync Aida appointment to Dentagest
        """
        # Ensure patient exists in Dentagest first
        if not appointment.patient.external_id:
            self.sync_patient_to_dentagest(appointment.patient)
        
        appointment_data = self._build_appointment_data(appointment)
        
        if appointment.external_id:
            # Update existing
            result = self.client.update_appointment(
                appointment_id=appointment.external_id,
                appointment_data=appointment_data
            )
        else:
            # Create new
            result = self.client.create_appointment(appointment_data)
            
            if result:
                appointment.external_id = result['id']
                appointment.save()
        
        return result is not None
    
    def pull_appointments_from_dentagest(self, start_date: str, end_date: str):
        """
        Import appointments from Dentagest to Aida
        """
        appointments = self.client.get_appointments(
            start_date=start_date,
            end_date=end_date
        )
        
        for appt_data in appointments:
            self._import_appointment(appt_data)
    
    def _build_patient_data(self, patient: Patient) -> Dict:
        """
        Convert Aida patient model to Dentagest format
        """
        return {
            'first_name': patient.first_name,
            'last_name': patient.last_name,
            'email': patient.email,
            'phone': patient.phone,
            'date_of_birth': patient.date_of_birth.isoformat() if patient.date_of_birth else None,
            'preferred_language': patient.preferred_language,
            # Add other fields as per Dentagest API
        }
    
    def _build_appointment_data(self, appointment: Appointment) -> Dict:
        """
        Convert Aida appointment model to Dentagest format
        """
        return {
            'patient_id': appointment.patient.external_id,
            'dentist_id': appointment.dentist.external_id if hasattr(appointment.dentist, 'external_id') else None,
            'scheduled_at': appointment.scheduled_at.isoformat(),
            'duration_minutes': appointment.duration_minutes,
            'appointment_type': appointment.appointment_type,
            'notes': appointment.notes,
            'status': appointment.status,
            # Add other fields as per Dentagest API
        }
    
    def _import_appointment(self, appt_data: Dict):
        """
        Import single appointment from Dentagest
        """
        # Implementation depends on data structure
        pass
```

### 4.4 Zawin Integration

Similar structure to Dentagest - create `apps/integrations/zawin/` with:
- `client.py` - API client
- `sync.py` - Synchronization service

### 4.5 Integration Strategy

**Sync Modes:**

1. **Real-time Sync (Preferred)**
   - Every appointment created in Aida → immediately sync to practice system
   - Webhook from practice system → update Aida
   - Requires robust API with webhooks

2. **Periodic Sync (Fallback)**
   - Celery task runs every 15 minutes
   - Pull recent changes from practice system
   - Push Aida changes to practice system
   - Handle conflicts (last-write-wins or manual review)

3. **Manual Sync (Emergency)**
   - Admin dashboard button to force sync
   - Use for troubleshooting

**Conflict Resolution:**
- If appointment exists in both systems with different data
- Priority: Practice management system is source of truth
- Log conflicts for manual review

---

## 5. Phase 3: Email Automation

### 5.1 Overview

**Goal:** Automatically process appointment requests from emails

**Timeline:** 2 weeks

**Complexity:** Medium (parsing natural language emails)

### 5.2 Email Processing Architecture

**Two Approaches:**

#### Option 1: IMAP Polling (Simpler)
```python
# Periodically check inbox via IMAP
# Process new emails
# Send replies via SMTP
```

#### Option 2: Email Webhooks (Better)
```python
# Use services like SendGrid, Mailgun, or AWS SES
# Receive emails as HTTP webhooks
# Faster, more reliable
```

### 5.3 Email Receiver Implementation (IMAP)

```python
# apps/channels/email/receiver.py

import imaplib
import email
from email.header import decode_header
from django.conf import settings
from apps.channels.email.parser import EmailParser
from apps.channels.email.sender import EmailSender
from apps.conversations.services import ConversationOrchestrator
import logging

logger = logging.getLogger(__name__)

class EmailReceiver:
    """
    Fetch and process emails from clinic inbox
    """
    
    def __init__(self, clinic_email: str, password: str):
        self.email = clinic_email
        self.password = password
        self.imap_server = settings.EMAIL_IMAP_SERVER  # e.g., 'imap.gmail.com'
        self.parser = EmailParser()
        self.sender = EmailSender()
        self.orchestrator = ConversationOrchestrator()
    
    def fetch_unread_emails(self):
        """
        Connect to IMAP and fetch unread emails
        """
        try:
            # Connect to IMAP server
            mail = imaplib.IMAP4_SSL(self.imap_server)
            mail.login(self.email, self.password)
            mail.select('inbox')
            
            # Search for unread emails
            status, messages = mail.search(None, 'UNSEEN')
            email_ids = messages[0].split()
            
            for email_id in email_ids:
                # Fetch email
                status, msg_data = mail.fetch(email_id, '(RFC822)')
                
                for response_part in msg_data:
                    if isinstance(response_part, tuple):
                        msg = email.message_from_bytes(response_part[1])
                        self.process_email(msg)
                
                # Mark as read
                mail.store(email_id, '+FLAGS', '\\Seen')
            
            mail.close()
            mail.logout()
            
        except Exception as e:
            logger.error(f"Error fetching emails: {e}")
    
    def process_email(self, msg):
        """
        Process individual email
        """
        # Extract sender
        from_email = msg.get('From')
        sender_email = self._extract_email_address(from_email)
        
        # Extract subject
        subject = self._decode_subject(msg.get('Subject'))
        
        # Extract body
        body = self._extract_body(msg)
        
        logger.info(f"Processing email from {sender_email}: {subject}")
        
        # Parse email to extract intent and data
        parsed_data = self.parser.parse_appointment_request(
            subject=subject,
            body=body,
            sender_email=sender_email
        )
        
        # Get or create conversation
        conversation = self._get_or_create_conversation(sender_email)
        
        # Generate AI response
        response = self.orchestrator.generate_response(
            conversation=conversation,
            user_message=f"Subject: {subject}\n\n{body}"
        )
        
        # Send reply email
        self.sender.send_reply(
            to_email=sender_email,
            subject=f"Re: {subject}",
            body=response,
            in_reply_to=msg.get('Message-ID')
        )
    
    def _extract_email_address(self, from_field: str) -> str:
        """
        Extract email address from 'From' field
        Example: "John Doe <john@example.com>" -> "john@example.com"
        """
        import re
        match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', from_field)
        return match.group(0) if match else from_field
    
    def _decode_subject(self, subject: str) -> str:
        """
        Decode email subject (handles encoded subjects)
        """
        if subject:
            decoded = decode_header(subject)[0]
            if isinstance(decoded[0], bytes):
                return decoded[0].decode(decoded[1] or 'utf-8')
            return decoded[0]
        return ""
    
    def _extract_body(self, msg) -> str:
        """
        Extract email body (text/plain preferred)
        """
        body = ""
        
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                if content_type == 'text/plain':
                    try:
                        body = part.get_payload(decode=True).decode()
                        break
                    except:
                        pass
        else:
            try:
                body = msg.get_payload(decode=True).decode()
            except:
                pass
        
        return body
    
    def _get_or_create_conversation(self, email_address: str):
        """
        Get or create conversation for this email thread
        """
        from apps.conversations.models import Conversation
        
        conversation = Conversation.objects.filter(
            channel='email',
            channel_identifier=email_address,
            status='active'
        ).first()
        
        if not conversation:
            conversation = Conversation.objects.create(
                channel='email',
                channel_identifier=email_address,
                status='active'
            )
        
        return conversation
```

```python
# apps/channels/email/parser.py

import re
from typing import Dict, Optional
from datetime import datetime

class EmailParser:
    """
    Parse emails to extract appointment-related information
    """
    
    def parse_appointment_request(
        self,
        subject: str,
        body: str,
        sender_email: str
    ) -> Dict:
        """
        Extract structured data from email
        """
        data = {
            'sender_email': sender_email,
            'subject': subject,
            'body': body,
            'intent': self._detect_intent(subject, body),
            'extracted_data': {}
        }
        
        # Extract phone number
        phone = self._extract_phone(body)
        if phone:
            data['extracted_data']['phone'] = phone
        
        # Extract date mentions
        dates = self._extract_dates(body)
        if dates:
            data['extracted_data']['mentioned_dates'] = dates
        
        # Detect urgency
        data['is_urgent'] = self._is_urgent(subject, body)
        
        return data
    
    def _detect_intent(self, subject: str, body: str) -> str:
        """
        Detect email intent (booking, cancellation, rescheduling, inquiry)
        """
        text = (subject + " " + body).lower()
        
        # Keywords for different intents
        booking_keywords = ['rendez-vous', 'appointment', 'réserver', 'book', 'prendre']
        cancel_keywords = ['annuler', 'cancel', 'supprimer', 'delete']
        reschedule_keywords = ['déplacer', 'reschedule', 'changer', 'change', 'modifier']
        
        if any(kw in text for kw in cancel_keywords):
            return 'cancellation'
        elif any(kw in text for kw in reschedule_keywords):
            return 'rescheduling'
        elif any(kw in text for kw in booking_keywords):
            return 'booking'
        else:
            return 'inquiry'
    
    def _extract_phone(self, text: str) -> Optional[str]:
        """
        Extract phone number from text
        """
        # Swiss phone number patterns
        patterns = [
            r'\+41\s?\d{2}\s?\d{3}\s?\d{2}\s?\d{2}',  # +41 79 123 45 67
            r'0\d{2}\s?\d{3}\s?\d{2}\s?\d{2}',        # 079 123 45 67
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0)
        
        return None
    
    def _extract_dates(self, text: str) -> list:
        """
        Extract date mentions from text
        """
        # This is simplified - use more sophisticated NLP in production
        dates = []
        
        # Common date patterns in French/English
        date_keywords = [
            'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche',
            'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday',
            'demain', 'tomorrow', 'aujourd\'hui', 'today'
        ]
        
        for keyword in date_keywords:
            if keyword in text.lower():
                dates.append(keyword)
        
        return dates
    
    def _is_urgent(self, subject: str, body: str) -> bool:
        """
        Detect if request is urgent
        """
        text = (subject + " " + body).lower()
        urgent_keywords = [
            'urgent', 'emergency', 'urgence', 'douleur', 'pain',
            'mal', 'hurt', 'aujourd\'hui', 'today', 'maintenant', 'now'
        ]
        
        return any(kw in text for kw in urgent_keywords)
```

```python
# apps/channels/email/sender.py

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

class EmailSender:
    """
    Send email responses
    """
    
    def __init__(self):
        self.smtp_server = settings.EMAIL_SMTP_SERVER  # e.g., 'smtp.gmail.com'
        self.smtp_port = settings.EMAIL_SMTP_PORT      # e.g., 587
        self.email = settings.EMAIL_HOST_USER
        self.password = settings.EMAIL_HOST_PASSWORD
    
    def send_reply(
        self,
        to_email: str,
        subject: str,
        body: str,
        in_reply_to: str = None
    ):
        """
        Send email reply
        """
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['From'] = self.email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            if in_reply_to:
                msg['In-Reply-To'] = in_reply_to
                msg['References'] = in_reply_to
            
            # Add body
            text_part = MIMEText(body, 'plain', 'utf-8')
            msg.attach(text_part)
            
            # Optional: Add HTML version
            html_body = self._format_html(body)
            html_part = MIMEText(html_body, 'html', 'utf-8')
            msg.attach(html_part)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email, self.password)
                server.send_message(msg)
            
            logger.info(f"Email sent to {to_email}")
            
        except Exception as e:
            logger.error(f"Error sending email: {e}")
            raise
    
    def _format_html(self, text_body: str) -> str:
        """
        Convert plain text to simple HTML
        """
        # Replace newlines with <br>
        html = text_body.replace('\n', '<br>')
        
        return f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6;">
            <p>{html}</p>
            <hr>
            <p style="color: #666; font-size: 12px;">
                Ceci est un message automatique de la clinique dentaire.
                Répondez à cet email pour nous contacter.
            </p>
        </body>
        </html>
        """
```

### 5.4 Celery Task for Email Polling

```python
# apps/channels/email/tasks.py

from celery import shared_task
from apps.channels.email.receiver import EmailReceiver
from apps.core.models import Clinic
import logging

logger = logging.getLogger(__name__)

@shared_task
def poll_clinic_emails():
    """
    Poll emails for all clinics with email integration enabled
    Runs every 5 minutes
    """
    clinics = Clinic.objects.filter(
        # Add filter for clinics with email integration enabled
    )
    
    for clinic in clinics:
        try:
            email_config = clinic.api_credentials.get('email', {})
            receiver = EmailReceiver(
                clinic_email=email_config['email'],
                password=email_config['password']
            )
            receiver.fetch_unread_emails()
            
        except Exception as e:
            logger.error(f"Error polling emails for clinic {clinic.id}: {e}")

# Configure in celerybeat schedule
# CELERYBEAT_SCHEDULE = {
#     'poll-emails': {
#         'task': 'apps.channels.email.tasks.poll_clinic_emails',
#         'schedule': 300.0,  # Every 5 minutes
#     },
# }
```

---

## 6. Phase 4: Voice Bot

### 6.1 Overview

**Goal:** AI voice assistant to handle phone calls for appointment booking

**Timeline:** 3-4 weeks

**Complexity:** HIGH (real-time speech, conversation management)

### 6.2 Voice Architecture

```
┌─────────────┐
│  Patient    │
│  Phone Call │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│  Twilio Voice   │◄─── Phone Number
└────────┬────────┘
         │
         │ WebSocket
         │
┌────────▼────────┐
│  Django Server  │
│  Voice Handler  │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌───────┐ ┌────────┐
│Whisper│ │ Claude │
│ STT   │ │   AI   │
└───┬───┘ └───┬────┘
    │         │
    └────┬────┘
         │
         ▼
   ┌──────────┐
   │   TTS    │
   │ (ElevenLabs/
   │  OpenAI) │
   └──────────┘
```

### 6.3 Twilio Voice Integration

```python
# apps/channels/voice/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('voice/incoming', views.incoming_call, name='incoming_call'),
    path('voice/stream', views.stream_audio, name='stream_audio'),
    path('voice/status', views.call_status, name='call_status'),
]
```

```python
# apps/channels/voice/twilio_webhook.py

from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from twilio.twiml.voice_response import VoiceResponse, Start
from django.conf import settings

@csrf_exempt
def incoming_call(request):
    """
    Handle incoming phone call
    """
    response = VoiceResponse()
    
    # Get caller's phone number
    from_number = request.POST.get('From')
    call_sid = request.POST.get('CallSid')
    
    # Greet caller
    response.say(
        "Bonjour, vous êtes bien à la clinique dentaire. Un instant s'il vous plaît.",
        voice='alice',
        language='fr-FR'
    )
    
    # Start audio stream for real-time conversation
    start = Start()
    start.stream(
        url=f'wss://{settings.DOMAIN}/voice/stream',
        track='inbound_track'
    )
    response.append(start)
    
    # Pause to keep call active
    response.pause(length=60)
    
    return HttpResponse(str(response), content_type='text/xml')
```

```python
# apps/channels/voice/call_handler.py

import asyncio
import websockets
import json
import base64
from openai import OpenAI
from anthropic import Anthropic
from apps.conversations.services import ConversationOrchestrator
import logging

logger = logging.getLogger(__name__)

class VoiceCallHandler:
    """
    Handle real-time voice conversation
    """
    
    def __init__(self):
        self.openai_client = OpenAI()  # For Whisper STT
        self.anthropic_client = Anthropic()  # For Claude AI
        self.orchestrator = ConversationOrchestrator()
        
        # For TTS - could use OpenAI TTS or ElevenLabs
        self.tts_client = OpenAI()
    
    async def handle_call_stream(self, websocket, path):
        """
        Handle WebSocket connection from Twilio for audio streaming
        """
        call_sid = None
        audio_buffer = []
        
        try:
            async for message in websocket:
                data = json.loads(message)
                event = data.get('event')
                
                if event == 'start':
                    call_sid = data['start']['callSid']
                    logger.info(f"Call started: {call_sid}")
                    
                    # Send initial greeting
                    await self.send_audio_response(
                        websocket,
                        "Bonjour, comment puis-je vous aider aujourd'hui?",
                        language='fr'
                    )
                
                elif event == 'media':
                    # Receive audio chunk from caller
                    payload = data['media']['payload']
                    audio_buffer.append(base64.b64decode(payload))
                    
                    # Process when we have enough audio (e.g., 2 seconds)
                    if len(audio_buffer) >= 20:  # Assuming chunks are ~100ms
                        await self.process_speech(websocket, audio_buffer, call_sid)
                        audio_buffer = []
                
                elif event == 'stop':
                    logger.info(f"Call ended: {call_sid}")
                    break
        
        except Exception as e:
            logger.error(f"Error in call stream: {e}")
    
    async def process_speech(self, websocket, audio_buffer: list, call_sid: str):
        """
        Convert speech to text, process with AI, respond
        """
        try:
            # Combine audio chunks
            audio_data = b''.join(audio_buffer)
            
            # Speech-to-Text with Whisper
            transcript = await self.transcribe_audio(audio_data)
            
            if not transcript:
                return
            
            logger.info(f"Transcribed: {transcript}")
            
            # Get conversation context
            conversation = self._get_conversation(call_sid)
            
            # Generate AI response
            response_text = self.orchestrator.generate_response(
                conversation=conversation,
                user_message=transcript
            )
            
            logger.info(f"AI Response: {response_text}")
            
            # Convert response to speech and send
            await self.send_audio_response(
                websocket,
                response_text,
                language=conversation.language
            )
        
        except Exception as e:
            logger.error(f"Error processing speech: {e}")
    
    async def transcribe_audio(self, audio_data: bytes) -> str:
        """
        Transcribe audio using OpenAI Whisper
        """
        try:
            # Save audio temporarily
            import tempfile
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_audio:
                temp_audio.write(audio_data)
                temp_audio_path = temp_audio.name
            
            # Transcribe
            with open(temp_audio_path, 'rb') as audio_file:
                transcript = self.openai_client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    language="fr"  # Can be auto-detected
                )
            
            # Clean up
            import os
            os.unlink(temp_audio_path)
            
            return transcript.text
        
        except Exception as e:
            logger.error(f"Transcription error: {e}")
            return ""
    
    async def send_audio_response(
        self,
        websocket,
        text: str,
        language: str = 'fr'
    ):
        """
        Convert text to speech and send to caller
        """
        try:
            # Text-to-Speech
            audio_data = await self.text_to_speech(text, language)
            
            # Send audio chunks via WebSocket
            # Twilio expects base64-encoded mulaw audio
            # This is simplified - actual implementation needs proper audio format conversion
            
            chunk_size = 160  # bytes
            for i in range(0, len(audio_data), chunk_size):
                chunk = audio_data[i:i + chunk_size]
                encoded = base64.b64encode(chunk).decode('utf-8')
                
                await websocket.send(json.dumps({
                    'event': 'media',
                    'media': {
                        'payload': encoded
                    }
                }))
                
                # Small delay to simulate real-time
                await asyncio.sleep(0.02)
        
        except Exception as e:
            logger.error(f"Error sending audio response: {e}")
    
    async def text_to_speech(self, text: str, language: str = 'fr') -> bytes:
        """
        Convert text to speech audio
        """
        try:
            # Option 1: OpenAI TTS
            response = self.tts_client.audio.speech.create(
                model="tts-1",
                voice="nova",  # or "alloy" for French
                input=text
            )
            
            return response.content
            
            # Option 2: ElevenLabs (better quality, more expensive)
            # from elevenlabs import generate, Voice
            # audio = generate(
            #     text=text,
            #     voice=Voice(voice_id="french_voice_id"),
            #     model="eleven_multilingual_v2"
            # )
            # return audio
        
        except Exception as e:
            logger.error(f"TTS error: {e}")
            return b""
    
    def _get_conversation(self, call_sid: str):
        """
        Get or create conversation for this call
        """
        from apps.conversations.models import Conversation
        
        conversation = Conversation.objects.filter(
            channel='voice',
            channel_identifier=call_sid,
            status='active'
        ).first()
        
        if not conversation:
            conversation = Conversation.objects.create(
                channel='voice',
                channel_identifier=call_sid,
                status='active'
            )
        
        return conversation
```

### 6.4 Language Detection for Voice

```python
# apps/channels/voice/language_detector.py

from langdetect import detect
import logging

logger = logging.getLogger(__name__)

class LanguageDetector:
    """
    Detect language from speech transcription
    """
    
    SUPPORTED_LANGUAGES = ['fr', 'en']
    
    def detect_language(self, text: str) -> str:
        """
        Detect language and return ISO code
        """
        try:
            detected = detect(text)
            
            if detected in self.SUPPORTED_LANGUAGES:
                return detected
            else:
                logger.warning(f"Unsupported language detected: {detected}, defaulting to French")
                return 'fr'
        
        except Exception as e:
            logger.error(f"Language detection error: {e}")
            return 'fr'  # Default to French
    
    def switch_language_if_needed(self, conversation, new_text: str):
        """
        Update conversation language if user switches language
        """
        detected_lang = self.detect_language(new_text)
        
        if conversation.language != detected_lang:
            logger.info(f"Switching language from {conversation.language} to {detected_lang}")
            conversation.language = detected_lang
            conversation.save()
```

### 6.5 Voice Bot Testing Considerations

**Challenges:**
- Real-time latency (aim for <2 second response time)
- Audio quality and noise handling
- Interruption handling (barge-in)
- Natural conversation flow
- Cost (Whisper + Claude + TTS per call)

**Testing Checklist:**
- [ ] Clear audio transcription in quiet environment
- [ ] Handling background noise
- [ ] French and English language switching
- [ ] Natural conversation flow
- [ ] Proper appointment booking completion
- [ ] Graceful error handling
- [ ] Call transfer to human if needed
- [ ] Cost per call monitoring

---

## 7. Infrastructure & DevOps

### 7.1 Docker Setup

```dockerfile
# Dockerfile

FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements/production.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Run migrations and collect static files
RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
```

```yaml
# docker-compose.yml

version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: aida_db
      POSTGRES_USER: aida_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  web:
    build: .
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8000
    volumes:
      - .:/app
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      - db
      - redis

  celery:
    build: .
    command: celery -A config worker -l info
    volumes:
      - .:/app
    env_file:
      - .env
    depends_on:
      - db
      - redis

  celery-beat:
    build: .
    command: celery -A config beat -l info
    volumes:
      - .:/app
    env_file:
      - .env
    depends_on:
      - db
      - redis

  nginx:
    image: nginx:alpine
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    ports:
      - "80:80"
      - "443:443"
    depends_on:
      - web

volumes:
  postgres_data:
  static_volume:
  media_volume:
```

### 7.2 Environment Configuration

```.env
# .env.example

# Django
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database
DB_NAME=aida_db
DB_USER=aida_user
DB_PASSWORD=strong-password-here
DB_HOST=db
DB_PORT=5432

# Redis
REDIS_URL=redis://redis:6379/0

# AI Services
ANTHROPIC_API_KEY=your-anthropic-key
OPENAI_API_KEY=your-openai-key
ELEVENLABS_API_KEY=your-elevenlabs-key  # Optional

# Twilio
TWILIO_ACCOUNT_SID=your-twilio-sid
TWILIO_AUTH_TOKEN=your-twilio-token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_PHONE_NUMBER=+41XXXXXXXXX

# Google Calendar
GOOGLE_CALENDAR_CREDENTIALS=/app/credentials/google-calendar.json

# Email
EMAIL_HOST_USER=clinic@example.com
EMAIL_HOST_PASSWORD=email-password
EMAIL_IMAP_SERVER=imap.gmail.com
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587

# Dentagest (when available)
DENTAGEST_API_KEY=your-api-key
DENTAGEST_BASE_URL=https://api.dentagest.ch

# Zawin (when available)
ZAWIN_API_KEY=your-api-key
ZAWIN_BASE_URL=https://api.zawin.ch

# Domain
DOMAIN=yourdomain.com
```

### 7.3 Deployment Checklist

**Pre-deployment:**
- [ ] All tests passing
- [ ] Environment variables configured
- [ ] Database migrations ready
- [ ] Static files collected
- [ ] SSL certificates configured
- [ ] Monitoring set up (Sentry, DataDog, etc.)
- [ ] Backup strategy defined

**Deployment Steps:**
1. Set up server (AWS EC2, DigitalOcean, etc.)
2. Install Docker and Docker Compose
3. Clone repository
4. Configure environment variables
5. Run `docker-compose up -d`
6. Run migrations: `docker-compose exec web python manage.py migrate`
7. Create superuser: `docker-compose exec web python manage.py createsuperuser`
8. Test all endpoints
9. Configure DNS
10. Set up SSL with Let's Encrypt
11. Configure backups

**Post-deployment:**
- [ ] Monitor logs for errors
- [ ] Test all channels (WhatsApp, Email, Voice)
- [ ] Verify webhooks are receiving data
- [ ] Check Celery tasks are running
- [ ] Verify database backups

---

## 8. Timeline & Milestones

### 8.1 Development Timeline

```
Week 1-2: Foundation & WhatsApp MVP
├─ Day 1-2: Project setup, database schema
├─ Day 3-4: Core models and API structure
├─ Day 5-7: WhatsApp webhook and basic conversation
└─ Day 8-10: Appointment booking logic and testing

Week 3-4: WhatsApp Completion & Integration Research
├─ Day 11-12: Multi-language support
├─ Day 13-14: Google Calendar integration
├─ Day 15-16: Celery tasks for reminders
├─ Day 17-18: Dentagest/Zawin API research
└─ Day 19-20: WhatsApp pilot testing with Dr. Abra

Week 5-6: Integration & Email
├─ Day 21-24: Practice management system integration
├─ Day 25-28: Email receiver and processor
├─ Day 29-30: Email testing and refinement

Week 7-9: Voice Bot
├─ Day 31-34: Twilio voice webhook setup
├─ Day 35-38: Real-time audio streaming
├─ Day 39-42: Speech-to-text and text-to-speech
├─ Day 43-45: Voice bot testing and optimization

Week 10: Admin Dashboard (Flutter)
├─ Day 46-48: Dashboard UI development
├─ Day 49-50: Analytics and monitoring

Week 11-12: Testing & Deployment
├─ Day 51-54: End-to-end testing
├─ Day 55-56: Performance optimization
├─ Day 57-58: Security audit
├─ Day 59-60: Production deployment and monitoring
```

### 8.2 Milestone Deliverables

**Milestone 1 (Week 2): WhatsApp MVP**
- ✅ WhatsApp bot can receive and respond to messages
- ✅ Basic appointment booking flow works
- ✅ Database stores conversations and appointments
- ✅ Demo ready for client

**Milestone 2 (Week 4): WhatsApp Production**
- ✅ Multi-language (French/English)
- ✅ New patient registration
- ✅ Google Calendar sync
- ✅ Automated reminders
- ✅ Ready for pilot with Dr. Abra's clinic

**Milestone 3 (Week 6): Full Automation**
- ✅ Email automation working
- ✅ Practice system integration (if API available)
- ✅ All channels functional

**Milestone 4 (Week 9): Voice Complete**
- ✅ Voice bot operational
- ✅ Real-time conversation handling
- ✅ Multi-language voice support

**Milestone 5 (Week 12): Production Launch**
- ✅ All channels tested and deployed
- ✅ Admin dashboard operational
- ✅ Monitoring and analytics in place
- ✅ Documentation complete
- ✅ Training materials for clinic staff

### 8.3 Risk Mitigation

**Risk 1: Practice Management API Unavailable**
- **Mitigation**: Build manual sync interface, CSV import/export
- **Impact**: Medium - reduces automation but doesn't block MVP

**Risk 2: Voice Bot Latency Issues**
- **Mitigation**: Optimize audio processing, use faster TTS/STT models
- **Impact**: High - poor user experience
- **Fallback**: Start with WhatsApp only, add voice later

**Risk 3: AI Response Quality**
- **Mitigation**: Extensive prompt engineering, human-in-the-loop for edge cases
- **Impact**: High - affects all channels
- **Solution**: Iterative testing and refinement

**Risk 4: Integration Complexity**
- **Mitigation**: Start with most critical integrations first
- **Impact**: Medium - may delay full automation
- **Solution**: Phased rollout

---

## Next Steps

1. **Immediate (This Week)**
   - Set up development environment
   - Create project repository
   - Initialize Django project structure
   - Set up database schema

2. **This Month**
   - Complete WhatsApp MVP
   - Test with internal team
   - Demo to Dr. Abra
   - Gather feedback

3. **Next Month**
   - Refine based on feedback
   - Add email automation
   - Research practice management APIs
   - Begin pilot deployment

4. **Follow-up Required**
   - Receive protocols and questionnaires from Dr. Abra
   - Investigate Dentagest and Zawin API availability
   - Confirm hosting and infrastructure requirements
   - Schedule technical review meeting

---

**Document Status:** Draft v1.0  
**Last Updated:** December 1, 2024  
**Author:** Maksym  
**Review Status:** Pending client approval
