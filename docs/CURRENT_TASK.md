# Task: WhatsApp Chat Bot Implementation

## Research

### Current State

**AI Chat Integration: NOT IMPLEMENTED**

The MedShift Scheduler project currently has no AI chat features. The following apps/features need to be created from scratch:

- `apps/conversations/` - Conversation and Message models
- `apps/channels/whatsapp/` - WhatsApp webhook and message handler
- `apps/integrations/ai_providers/` - Claude API integration
- Celery background tasks for async processing
- Redis for message queue

### Existing Infrastructure to Leverage

| Component | Status | Location |
|-----------|--------|----------|
| Django 5.0 | ✅ Ready | config/settings/ |
| PostgreSQL | ✅ Ready | docker-compose.yml |
| Redis | ✅ Ready | docker-compose.yml |
| TimeStampedModel | ✅ Ready | apps/core/models.py |
| User model | ✅ Ready | apps/accounts/models.py |
| Employee model | ✅ Ready | apps/employees/models.py |

### Dependencies Required (by Phase)

**Phase 1 - Foundation:**
```txt
# No new dependencies needed - just models and app structure
```

**Phase 2 - Claude AI:**
```txt
anthropic>=0.18.0       # Claude AI API
```

**Phase 3 - WhatsApp:**
```txt
requests>=2.31.0        # HTTP client (already in project)
# Using Meta WhatsApp Business API directly (no Twilio)
```

**Phase 4 - Celery:**
```txt
# Already in requirements/production.txt:
# - celery==5.3.4
# - redis==5.0.1
# - django-celery-beat==2.5.0
# - django-celery-results==2.5.1
# Just need to configure config/celery.py and settings
```

### Files to Create

```
apps/
├── conversations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py          # Conversation, Message
│   ├── services.py        # ConversationOrchestrator
│   └── migrations/
│
├── channels/
│   ├── __init__.py
│   └── whatsapp/
│       ├── __init__.py
│       ├── urls.py
│       ├── webhook.py     # Webhook endpoints
│       ├── services.py    # WhatsAppMessageHandler
│       └── tasks.py       # Celery tasks
│
└── integrations/
    ├── __init__.py
    └── ai_providers/
        ├── __init__.py
        └── claude.py      # Claude API wrapper
```

### Configuration Required

```python
# config/settings/base.py additions
INSTALLED_APPS += [
    'apps.conversations',
    'apps.channels',
    'apps.integrations',
]
```

---

## Plan

### Phase 1: Foundation (Models & App Structure)

#### 1.1 Create `apps/conversations/` app structure
**Files to create:**
```
apps/conversations/
├── __init__.py
├── admin.py
├── apps.py
├── models.py
├── services.py          # ConversationOrchestrator (Phase 2)
├── urls.py
├── migrations/
│   └── __init__.py
└── tests/
    ├── __init__.py
    ├── test_models.py
    └── test_services.py
```

**Specific changes:**

**`apps/conversations/__init__.py`:**
```python
# Empty file
```

**`apps/conversations/apps.py`:**
```python
from django.apps import AppConfig

class ConversationsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.conversations'
    verbose_name = 'Conversations'
```

**`apps/conversations/models.py`:**
```python
from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.core.models import TimeStampedModel
from apps.employees.models import Employee

class Conversation(TimeStampedModel):
    """Conversation with external channel (WhatsApp, etc.)."""

    class Channel(models.TextChoices):
        WHATSAPP = 'whatsapp', _('WhatsApp')
        EMAIL = 'email', _('Email')
        VOICE = 'voice', _('Voice')

    class Status(models.TextChoices):
        ACTIVE = 'active', _('Active')
        CLOSED = 'closed', _('Closed')
        ARCHIVED = 'archived', _('Archived')

    channel = models.CharField(
        _('channel'),
        max_length=50,
        choices=Channel.choices,
        default=Channel.WHATSAPP
    )
    channel_identifier = models.CharField(
        _('channel identifier'),
        max_length=255,
        help_text=_('Phone number, email, or other identifier')
    )
    language = models.CharField(
        _('language'),
        max_length=5,
        default='fr',
        help_text=_('ISO language code (fr, en, de, it, es)')
    )
    status = models.CharField(
        _('status'),
        max_length=50,
        choices=Status.choices,
        default=Status.ACTIVE
    )
    context = models.JSONField(
        _('context'),
        default=dict,
        blank=True,
        help_text=_('Additional context data for AI')
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='conversations',
        verbose_name=_('linked employee')
    )

    class Meta:
        verbose_name = _('conversation')
        verbose_name_plural = _('conversations')
        ordering = ['-updated_at']
        indexes = [
            models.Index(fields=['channel', 'channel_identifier']),
            models.Index(fields=['status']),
            models.Index(fields=['-updated_at']),
        ]

    def __str__(self):
        return f"{self.get_channel_display()} - {self.channel_identifier}"


class Message(TimeStampedModel):
    """Individual message within a conversation."""

    class Role(models.TextChoices):
        USER = 'user', _('User')
        ASSISTANT = 'assistant', _('Assistant')
        SYSTEM = 'system', _('System')

    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name='messages',
        verbose_name=_('conversation')
    )
    role = models.CharField(
        _('role'),
        max_length=50,
        choices=Role.choices
    )
    content = models.TextField(_('content'))
    metadata = models.JSONField(
        _('metadata'),
        default=dict,
        blank=True,
        help_text=_('Channel-specific metadata (message_id, timestamps, etc.)')
    )

    class Meta:
        verbose_name = _('message')
        verbose_name_plural = _('messages')
        ordering = ['created_at']
        indexes = [
            models.Index(fields=['conversation', 'created_at']),
        ]

    def __str__(self):
        return f"{self.get_role_display()}: {self.content[:50]}..."
```

**`apps/conversations/admin.py`:**
```python
from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Conversation, Message

class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    readonly_fields = ('created_at', 'role', 'content')
    can_delete = False

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('channel_identifier', 'channel', 'status', 'language', 'updated_at')
    list_filter = ('channel', 'status', 'language')
    search_fields = ('channel_identifier',)
    readonly_fields = ('created_at', 'updated_at')
    inlines = [MessageInline]

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('conversation', 'role', 'short_content', 'created_at')
    list_filter = ('role', 'created_at')
    search_fields = ('content', 'conversation__channel_identifier')
    readonly_fields = ('created_at',)

    def short_content(self, obj):
        return obj.content[:100] + '...' if len(obj.content) > 100 else obj.content
    short_content.short_description = _('Content')
```

**Verification:**
```bash
python manage.py check
python manage.py makemigrations conversations
python manage.py migrate
```

**Tests to write (`apps/conversations/tests/test_models.py`):**
- `test_conversation_creation` - Create conversation with required fields
- `test_conversation_channel_choices` - Verify channel enum works
- `test_conversation_status_choices` - Verify status enum works
- `test_message_creation` - Create message linked to conversation
- `test_message_cascade_delete` - Delete conversation deletes messages
- `test_conversation_ordering` - Verify ordered by -updated_at
- `test_message_ordering` - Verify ordered by created_at

---

#### 1.2 Create `apps/channels/` app structure
**Files to create:**
```
apps/channels/
├── __init__.py
├── apps.py
└── whatsapp/
    ├── __init__.py
    ├── client.py        # Meta Graph API client (Phase 3)
    ├── services.py      # WhatsAppMessageHandler (Phase 3)
    ├── webhook.py       # Webhook views (Phase 3)
    ├── urls.py          # URL routing (Phase 3)
    ├── tasks.py         # Celery tasks (Phase 4)
    └── tests/
        ├── __init__.py
        ├── test_client.py
        ├── test_webhook.py
        └── test_services.py
```

**`apps/channels/__init__.py`:**
```python
# Empty file
```

**`apps/channels/apps.py`:**
```python
from django.apps import AppConfig

class ChannelsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.channels'
    verbose_name = 'Communication Channels'
```

**`apps/channels/whatsapp/__init__.py`:**
```python
# Empty file
```

**Verification:**
```bash
python manage.py check
```

---

#### 1.3 Create `apps/integrations/` app structure
**Files to create:**
```
apps/integrations/
├── __init__.py
├── apps.py
└── ai_providers/
    ├── __init__.py
    ├── base.py          # Base AI provider interface (Phase 2)
    ├── claude.py        # Claude API wrapper (Phase 2)
    └── tests/
        ├── __init__.py
        └── test_claude.py
```

**`apps/integrations/__init__.py`:**
```python
# Empty file
```

**`apps/integrations/apps.py`:**
```python
from django.apps import AppConfig

class IntegrationsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.integrations'
    verbose_name = 'External Integrations'
```

**`apps/integrations/ai_providers/__init__.py`:**
```python
# Empty file
```

**Verification:**
```bash
python manage.py check
```

---

#### 1.4 Update `config/settings/base.py`
**File:** `config/settings/base.py`

**Add to INSTALLED_APPS (after existing apps):**
```python
INSTALLED_APPS = [
    # ... existing apps ...

    # Chat & AI apps
    'apps.conversations',
    'apps.channels',
    'apps.integrations',
]
```

**Add new settings section (after existing settings):**
```python
# =============================================================================
# WHATSAPP CONFIGURATION
# =============================================================================
WHATSAPP_PHONE_NUMBER_ID = env('WHATSAPP_PHONE_NUMBER_ID', default='')
WHATSAPP_ACCESS_TOKEN = env('WHATSAPP_ACCESS_TOKEN', default='')
WHATSAPP_VERIFY_TOKEN = env('WHATSAPP_VERIFY_TOKEN', default='medshift-verify-token')
WHATSAPP_APP_SECRET = env('WHATSAPP_APP_SECRET', default='')
WHATSAPP_API_VERSION = env('WHATSAPP_API_VERSION', default='v18.0')

# =============================================================================
# CLAUDE AI CONFIGURATION
# =============================================================================
ANTHROPIC_API_KEY = env('ANTHROPIC_API_KEY', default='')
CLAUDE_MODEL = env('CLAUDE_MODEL', default='claude-3-haiku-20240307')
CLAUDE_MAX_TOKENS = env.int('CLAUDE_MAX_TOKENS', default=1024)
```

**Verification:**
```bash
python manage.py check
```

---

#### 1.5 Run migrations

**Execution:**
```bash
python manage.py makemigrations conversations
python manage.py migrate
```

**Verification:**
```bash
python manage.py showmigrations conversations
# Should show:
# conversations
#  [X] 0001_initial

python manage.py shell -c "from apps.conversations.models import Conversation, Message; print('Models OK')"
```

---

### Phase 2: Claude AI Integration

#### 2.1 Create AI provider base class
**File:** `apps/integrations/ai_providers/base.py`

```python
from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseAIProvider(ABC):
    """Abstract base class for AI providers."""

    @abstractmethod
    def generate_response(
        self,
        messages: List[Dict[str, str]],
        system_prompt: str,
        **kwargs
    ) -> str:
        """Generate a response from the AI model."""
        pass

    @abstractmethod
    def is_configured(self) -> bool:
        """Check if the provider is properly configured."""
        pass
```

**Verification:**
```bash
python manage.py check
```

---

#### 2.2 Create Claude API wrapper
**File:** `apps/integrations/ai_providers/claude.py`

```python
import logging
from typing import List, Dict, Any, Optional
from django.conf import settings
from .base import BaseAIProvider

logger = logging.getLogger(__name__)

class ClaudeProvider(BaseAIProvider):
    """Claude AI API wrapper using Anthropic SDK."""

    def __init__(self):
        self.api_key = settings.ANTHROPIC_API_KEY
        self.model = settings.CLAUDE_MODEL
        self.max_tokens = settings.CLAUDE_MAX_TOKENS
        self._client = None

    @property
    def client(self):
        """Lazy load Anthropic client."""
        if self._client is None:
            try:
                import anthropic
                self._client = anthropic.Anthropic(api_key=self.api_key)
            except ImportError:
                raise ImportError("anthropic package not installed. Run: pip install anthropic")
        return self._client

    def is_configured(self) -> bool:
        """Check if Claude API is configured."""
        return bool(self.api_key)

    def generate_response(
        self,
        messages: List[Dict[str, str]],
        system_prompt: str,
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> str:
        """
        Generate a response from Claude.

        Args:
            messages: List of message dicts with 'role' and 'content'
            system_prompt: System prompt for Claude
            model: Override default model
            max_tokens: Override default max tokens

        Returns:
            Generated response text
        """
        if not self.is_configured():
            logger.error("Claude API not configured")
            raise ValueError("Claude API key not configured")

        try:
            response = self.client.messages.create(
                model=model or self.model,
                max_tokens=max_tokens or self.max_tokens,
                system=system_prompt,
                messages=messages
            )
            return response.content[0].text
        except Exception as e:
            logger.error(f"Claude API error: {e}")
            raise
```

**Add to requirements/base.txt:**
```
anthropic>=0.18.0
```

**Verification:**
```bash
pip install anthropic>=0.18.0
python manage.py check
python manage.py shell -c "from apps.integrations.ai_providers.claude import ClaudeProvider; p = ClaudeProvider(); print('Configured:', p.is_configured())"
```

---

#### 2.3 Create ConversationOrchestrator service
**File:** `apps/conversations/services.py`

```python
import logging
from typing import Optional, Dict, Any
from django.conf import settings
from django.utils.translation import gettext as _
from .models import Conversation, Message
from apps.integrations.ai_providers.claude import ClaudeProvider

logger = logging.getLogger(__name__)

class ConversationOrchestrator:
    """
    Orchestrates AI conversations across channels.
    Handles message history, system prompts, and AI responses.
    """

    # System prompts by language
    SYSTEM_PROMPTS = {
        'fr': """Tu es MedAssist, un assistant virtuel pour une clinique médicale suisse.
Tu dois:
- Être poli, professionnel et empathique
- Répondre en français
- Aider avec les questions de prise de rendez-vous
- Ne jamais donner de conseils médicaux
- Orienter vers le personnel médical pour les urgences
- Collecter: nom, prénom, date de naissance, numéro de téléphone, motif de consultation

Contexte actuel:
{context}""",

        'en': """You are MedAssist, a virtual assistant for a Swiss medical clinic.
You must:
- Be polite, professional and empathetic
- Respond in English
- Help with appointment scheduling questions
- Never give medical advice
- Refer to medical staff for emergencies
- Collect: first name, last name, date of birth, phone number, reason for consultation

Current context:
{context}""",

        'de': """Du bist MedAssist, ein virtueller Assistent für eine Schweizer Klinik.
Du musst:
- Höflich, professionell und einfühlsam sein
- Auf Deutsch antworten
- Bei Terminvereinbarungen helfen
- Niemals medizinische Ratschläge geben
- Bei Notfällen an das medizinische Personal verweisen
- Erfassen: Vorname, Nachname, Geburtsdatum, Telefonnummer, Konsultationsgrund

Aktueller Kontext:
{context}""",

        'it': """Sei MedAssist, un assistente virtuale per una clinica medica svizzera.
Devi:
- Essere cortese, professionale ed empatico
- Rispondere in italiano
- Aiutare con le domande sulla prenotazione degli appuntamenti
- Mai dare consigli medici
- Indirizzare al personale medico per le emergenze
- Raccogliere: nome, cognome, data di nascita, numero di telefono, motivo della consultazione

Contesto attuale:
{context}""",

        'es': """Eres MedAssist, un asistente virtual para una clínica médica suiza.
Debes:
- Ser cortés, profesional y empático
- Responder en español
- Ayudar con preguntas sobre citas
- Nunca dar consejos médicos
- Derivar al personal médico para emergencias
- Recopilar: nombre, apellido, fecha de nacimiento, número de teléfono, motivo de consulta

Contexto actual:
{context}""",
    }

    def __init__(self, ai_provider: Optional[ClaudeProvider] = None):
        self.ai_provider = ai_provider or ClaudeProvider()

    def get_or_create_conversation(
        self,
        channel: str,
        channel_identifier: str,
        language: str = 'fr'
    ) -> Conversation:
        """Get existing active conversation or create new one."""
        conversation, created = Conversation.objects.get_or_create(
            channel=channel,
            channel_identifier=channel_identifier,
            status=Conversation.Status.ACTIVE,
            defaults={'language': language}
        )
        if created:
            logger.info(f"Created new conversation: {conversation}")
        return conversation

    def add_user_message(
        self,
        conversation: Conversation,
        content: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Message:
        """Add a user message to the conversation."""
        return Message.objects.create(
            conversation=conversation,
            role=Message.Role.USER,
            content=content,
            metadata=metadata or {}
        )

    def add_assistant_message(
        self,
        conversation: Conversation,
        content: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Message:
        """Add an assistant message to the conversation."""
        return Message.objects.create(
            conversation=conversation,
            role=Message.Role.ASSISTANT,
            content=content,
            metadata=metadata or {}
        )

    def build_message_history(
        self,
        conversation: Conversation,
        limit: int = 20
    ) -> list:
        """Build message history for AI context."""
        messages = conversation.messages.order_by('-created_at')[:limit]
        return [
            {'role': msg.role, 'content': msg.content}
            for msg in reversed(messages)
        ]

    def build_system_prompt(self, conversation: Conversation) -> str:
        """Build system prompt with context."""
        language = conversation.language
        template = self.SYSTEM_PROMPTS.get(language, self.SYSTEM_PROMPTS['en'])

        # Build context string
        context_parts = []
        if conversation.employee:
            context_parts.append(f"Linked employee: {conversation.employee.user.get_full_name()}")
        if conversation.context:
            for key, value in conversation.context.items():
                context_parts.append(f"{key}: {value}")

        context_str = '\n'.join(context_parts) if context_parts else 'None'
        return template.format(context=context_str)

    def generate_response(
        self,
        conversation: Conversation,
        user_message: str,
        message_metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Process user message and generate AI response.

        Args:
            conversation: The conversation object
            user_message: The user's message text
            message_metadata: Optional metadata (message_id, etc.)

        Returns:
            AI-generated response text
        """
        # Save user message
        self.add_user_message(conversation, user_message, message_metadata)

        # Build AI context
        messages = self.build_message_history(conversation)
        system_prompt = self.build_system_prompt(conversation)

        # Generate response
        try:
            response = self.ai_provider.generate_response(
                messages=messages,
                system_prompt=system_prompt
            )
        except Exception as e:
            logger.error(f"AI generation failed: {e}")
            # Fallback response
            response = self._get_fallback_response(conversation.language)

        # Save assistant message
        self.add_assistant_message(conversation, response)

        return response

    def _get_fallback_response(self, language: str) -> str:
        """Return fallback response when AI fails."""
        fallbacks = {
            'fr': "Désolé, je rencontre des difficultés techniques. Veuillez réessayer ou contacter la clinique directement.",
            'en': "Sorry, I'm experiencing technical difficulties. Please try again or contact the clinic directly.",
            'de': "Entschuldigung, ich habe technische Schwierigkeiten. Bitte versuchen Sie es erneut oder kontaktieren Sie die Klinik direkt.",
            'it': "Mi scusi, sto riscontrando difficoltà tecniche. Per favore riprovi o contatti direttamente la clinica.",
            'es': "Lo siento, estoy experimentando dificultades técnicas. Por favor, inténtelo de nuevo o contacte directamente con la clínica.",
        }
        return fallbacks.get(language, fallbacks['en'])
```

**Verification:**
```bash
python manage.py check
python manage.py shell -c "from apps.conversations.services import ConversationOrchestrator; o = ConversationOrchestrator(); print('Service OK')"
```

**Tests to write (`apps/conversations/tests/test_services.py`):**
- `test_get_or_create_conversation_new` - Creates new conversation
- `test_get_or_create_conversation_existing` - Returns existing active conversation
- `test_add_user_message` - Adds user message correctly
- `test_add_assistant_message` - Adds assistant message correctly
- `test_build_message_history_ordering` - Messages in correct order
- `test_build_message_history_limit` - Respects limit parameter
- `test_build_system_prompt_french` - French prompt generated
- `test_build_system_prompt_with_context` - Context included in prompt
- `test_generate_response_mocked` - Full flow with mocked AI (use unittest.mock)
- `test_fallback_response_on_error` - Fallback returned on AI error

---

### Phase 3: WhatsApp Integration (Meta Business API)

#### 3.1 Create Meta Graph API client
**File:** `apps/channels/whatsapp/client.py`

```python
import hmac
import hashlib
import logging
import requests
from typing import Optional, Dict, Any
from django.conf import settings

logger = logging.getLogger(__name__)

class WhatsAppClient:
    """Client for Meta WhatsApp Business API."""

    BASE_URL = "https://graph.facebook.com"

    def __init__(self):
        self.phone_number_id = settings.WHATSAPP_PHONE_NUMBER_ID
        self.access_token = settings.WHATSAPP_ACCESS_TOKEN
        self.verify_token = settings.WHATSAPP_VERIFY_TOKEN
        self.app_secret = settings.WHATSAPP_APP_SECRET
        self.api_version = settings.WHATSAPP_API_VERSION

    @property
    def messages_url(self) -> str:
        """URL for sending messages."""
        return f"{self.BASE_URL}/{self.api_version}/{self.phone_number_id}/messages"

    def is_configured(self) -> bool:
        """Check if WhatsApp is configured."""
        return bool(self.phone_number_id and self.access_token)

    def verify_webhook_signature(self, payload: bytes, signature: str) -> bool:
        """
        Verify webhook signature from Meta.

        Args:
            payload: Raw request body
            signature: X-Hub-Signature-256 header value

        Returns:
            True if signature is valid
        """
        if not self.app_secret:
            logger.warning("App secret not configured, skipping signature verification")
            return True

        expected_signature = hmac.new(
            self.app_secret.encode('utf-8'),
            payload,
            hashlib.sha256
        ).hexdigest()

        # Signature format: sha256=xxx
        if signature.startswith('sha256='):
            signature = signature[7:]

        return hmac.compare_digest(expected_signature, signature)

    def send_text_message(self, to: str, text: str) -> Dict[str, Any]:
        """
        Send text message via WhatsApp.

        Args:
            to: Recipient phone number (with country code, no +)
            text: Message text

        Returns:
            API response dict
        """
        if not self.is_configured():
            raise ValueError("WhatsApp API not configured")

        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }

        payload = {
            'messaging_product': 'whatsapp',
            'recipient_type': 'individual',
            'to': to,
            'type': 'text',
            'text': {'body': text}
        }

        try:
            response = requests.post(
                self.messages_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            result = response.json()
            logger.info(f"Message sent to {to}: {result.get('messages', [{}])[0].get('id')}")
            return result
        except requests.RequestException as e:
            logger.error(f"Failed to send WhatsApp message: {e}")
            raise

    def mark_as_read(self, message_id: str) -> bool:
        """Mark message as read."""
        if not self.is_configured():
            return False

        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }

        payload = {
            'messaging_product': 'whatsapp',
            'status': 'read',
            'message_id': message_id
        }

        try:
            response = requests.post(
                self.messages_url,
                headers=headers,
                json=payload,
                timeout=10
            )
            return response.ok
        except requests.RequestException:
            return False
```

**Verification:**
```bash
python manage.py check
python manage.py shell -c "from apps.channels.whatsapp.client import WhatsAppClient; c = WhatsAppClient(); print('Configured:', c.is_configured())"
```

---

#### 3.2 Create WhatsAppMessageHandler service
**File:** `apps/channels/whatsapp/services.py`

```python
import logging
from typing import Optional, Dict, Any
from .client import WhatsAppClient
from apps.conversations.services import ConversationOrchestrator
from apps.conversations.models import Conversation

logger = logging.getLogger(__name__)

class WhatsAppMessageHandler:
    """Handles incoming WhatsApp messages."""

    def __init__(
        self,
        client: Optional[WhatsAppClient] = None,
        orchestrator: Optional[ConversationOrchestrator] = None
    ):
        self.client = client or WhatsAppClient()
        self.orchestrator = orchestrator or ConversationOrchestrator()

    def parse_webhook_payload(self, payload: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Parse incoming webhook payload from Meta.

        Returns:
            Dict with 'phone', 'message_id', 'text', 'timestamp' or None if not a text message
        """
        try:
            entry = payload.get('entry', [{}])[0]
            changes = entry.get('changes', [{}])[0]
            value = changes.get('value', {})

            # Check if this is a message notification
            messages = value.get('messages', [])
            if not messages:
                return None

            message = messages[0]

            # Only handle text messages for now
            if message.get('type') != 'text':
                logger.info(f"Ignoring non-text message type: {message.get('type')}")
                return None

            return {
                'phone': message.get('from'),
                'message_id': message.get('id'),
                'text': message.get('text', {}).get('body', ''),
                'timestamp': message.get('timestamp'),
            }
        except (KeyError, IndexError) as e:
            logger.error(f"Failed to parse webhook payload: {e}")
            return None

    def detect_language(self, text: str) -> str:
        """
        Simple language detection based on common words.
        In production, use a proper library or AI.
        """
        text_lower = text.lower()

        # French indicators
        french_words = ['bonjour', 'merci', 'oui', 'non', 'je', 'vous', 'rendez-vous', 'salut']
        if any(word in text_lower for word in french_words):
            return 'fr'

        # German indicators
        german_words = ['hallo', 'danke', 'ja', 'nein', 'ich', 'sie', 'termin', 'guten']
        if any(word in text_lower for word in german_words):
            return 'de'

        # Italian indicators
        italian_words = ['ciao', 'grazie', 'sì', 'no', 'io', 'appuntamento', 'buongiorno']
        if any(word in text_lower for word in italian_words):
            return 'it'

        # Spanish indicators
        spanish_words = ['hola', 'gracias', 'sí', 'no', 'yo', 'cita', 'buenos']
        if any(word in text_lower for word in spanish_words):
            return 'es'

        # Default to French (Swiss clinic)
        return 'fr'

    def handle_message(self, payload: Dict[str, Any]) -> Optional[str]:
        """
        Handle incoming WhatsApp message.

        Args:
            payload: Webhook payload from Meta

        Returns:
            Response sent to user, or None if not processed
        """
        parsed = self.parse_webhook_payload(payload)
        if not parsed:
            return None

        phone = parsed['phone']
        text = parsed['text']
        message_id = parsed['message_id']

        logger.info(f"Processing message from {phone}: {text[:50]}...")

        # Mark as read
        self.client.mark_as_read(message_id)

        # Get or create conversation
        language = self.detect_language(text)
        conversation = self.orchestrator.get_or_create_conversation(
            channel=Conversation.Channel.WHATSAPP,
            channel_identifier=phone,
            language=language
        )

        # Generate AI response
        metadata = {'whatsapp_message_id': message_id}
        response = self.orchestrator.generate_response(
            conversation=conversation,
            user_message=text,
            message_metadata=metadata
        )

        # Send response
        try:
            self.client.send_text_message(phone, response)
            return response
        except Exception as e:
            logger.error(f"Failed to send response: {e}")
            return None
```

**Verification:**
```bash
python manage.py check
```

---

#### 3.3 Create webhook views
**File:** `apps/channels/whatsapp/webhook.py`

```python
import json
import logging
from django.http import HttpResponse, JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.conf import settings
from .client import WhatsAppClient
from .services import WhatsAppMessageHandler

logger = logging.getLogger(__name__)

@method_decorator(csrf_exempt, name='dispatch')
class WhatsAppWebhookView(View):
    """WhatsApp webhook endpoint for Meta Business API."""

    def get(self, request):
        """
        Webhook verification (GET request from Meta).

        Meta sends:
        - hub.mode: should be 'subscribe'
        - hub.verify_token: should match our WHATSAPP_VERIFY_TOKEN
        - hub.challenge: return this to verify
        """
        mode = request.GET.get('hub.mode')
        token = request.GET.get('hub.verify_token')
        challenge = request.GET.get('hub.challenge')

        if mode == 'subscribe' and token == settings.WHATSAPP_VERIFY_TOKEN:
            logger.info("WhatsApp webhook verified successfully")
            return HttpResponse(challenge, content_type='text/plain')

        logger.warning(f"WhatsApp webhook verification failed: mode={mode}")
        return HttpResponse('Verification failed', status=403)

    def post(self, request):
        """
        Handle incoming webhook messages (POST from Meta).
        """
        # Verify signature
        client = WhatsAppClient()
        signature = request.headers.get('X-Hub-Signature-256', '')

        if not client.verify_webhook_signature(request.body, signature):
            logger.warning("Invalid webhook signature")
            return HttpResponse('Invalid signature', status=403)

        # Parse payload
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            logger.error("Invalid JSON in webhook payload")
            return HttpResponse('Invalid JSON', status=400)

        # Process message
        handler = WhatsAppMessageHandler()
        try:
            handler.handle_message(payload)
        except Exception as e:
            logger.error(f"Error processing webhook: {e}")
            # Return 200 to prevent Meta from retrying

        # Always return 200 to acknowledge receipt
        return HttpResponse('OK', status=200)
```

**Verification:**
```bash
python manage.py check
```

---

#### 3.4 Create URL routing
**File:** `apps/channels/whatsapp/urls.py`

```python
from django.urls import path
from .webhook import WhatsAppWebhookView

app_name = 'whatsapp'

urlpatterns = [
    path('webhook/', WhatsAppWebhookView.as_view(), name='webhook'),
]
```

---

#### 3.5 Add WhatsApp URLs to main config
**File:** `config/urls.py`

**Add to urlpatterns:**
```python
urlpatterns = [
    # ... existing patterns ...

    # API endpoints
    path('api/whatsapp/', include('apps.channels.whatsapp.urls', namespace='whatsapp')),
]
```

**Verification:**
```bash
python manage.py check
python manage.py runserver
# In another terminal:
curl "http://localhost:8000/api/whatsapp/webhook/?hub.mode=subscribe&hub.verify_token=medshift-verify-token&hub.challenge=test123"
# Should return: test123
```

**Tests to write (`apps/channels/whatsapp/tests/`):**

**`test_client.py`:**
- `test_verify_webhook_signature_valid` - Valid signature passes
- `test_verify_webhook_signature_invalid` - Invalid signature fails
- `test_send_text_message_success` - Mocked API call succeeds
- `test_send_text_message_not_configured` - Raises when not configured

**`test_webhook.py`:**
- `test_webhook_verification_success` - GET returns challenge
- `test_webhook_verification_wrong_token` - GET returns 403
- `test_webhook_post_valid_message` - POST processes message
- `test_webhook_post_invalid_signature` - POST returns 403
- `test_webhook_post_invalid_json` - POST returns 400

**`test_services.py`:**
- `test_parse_webhook_payload_text_message` - Parses correctly
- `test_parse_webhook_payload_non_text` - Returns None for non-text
- `test_detect_language_french` - Detects French
- `test_detect_language_german` - Detects German
- `test_handle_message_full_flow` - Full integration test (mocked)

---

### Phase 4: Celery Background Tasks

#### 4.1 Configure Celery
**File:** `config/celery.py`

```python
import os
from celery import Celery

# Set default Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')

app = Celery('medshift')

# Load config from Django settings with CELERY_ prefix
app.config_from_object('django.conf:settings', namespace='CELERY')

# Auto-discover tasks in all installed apps
app.autodiscover_tasks()

@app.task(bind=True, ignore_result=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
```

**File:** `config/__init__.py` (update)

```python
from .celery import app as celery_app

__all__ = ('celery_app',)
```

**Add to `config/settings/base.py`:**
```python
# =============================================================================
# CELERY CONFIGURATION
# =============================================================================
CELERY_BROKER_URL = env('CELERY_BROKER_URL', default='redis://localhost:6379/0')
CELERY_RESULT_BACKEND = env('CELERY_RESULT_BACKEND', default='redis://localhost:6379/0')
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = 'Europe/Zurich'
CELERY_TASK_TRACK_STARTED = True
CELERY_TASK_TIME_LIMIT = 30 * 60  # 30 minutes
```

**Verification:**
```bash
python manage.py check
celery -A config worker -l info
# Should start without errors
```

---

#### 4.2 Create Celery tasks for WhatsApp
**File:** `apps/channels/whatsapp/tasks.py`

```python
import logging
from celery import shared_task
from .services import WhatsAppMessageHandler

logger = logging.getLogger(__name__)

@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={'max_retries': 3}
)
def process_whatsapp_message(self, payload: dict):
    """
    Process incoming WhatsApp message asynchronously.

    Args:
        payload: Webhook payload from Meta
    """
    logger.info(f"Processing WhatsApp message task: {self.request.id}")

    handler = WhatsAppMessageHandler()
    try:
        response = handler.handle_message(payload)
        if response:
            logger.info(f"Task {self.request.id} completed, response sent")
        else:
            logger.info(f"Task {self.request.id} completed, no response needed")
    except Exception as e:
        logger.error(f"Task {self.request.id} failed: {e}")
        raise
```

**Update `apps/channels/whatsapp/webhook.py` to use async:**
```python
# In the post method, replace direct handler.handle_message() with:
from .tasks import process_whatsapp_message

def post(self, request):
    # ... signature verification ...

    # Process message asynchronously
    process_whatsapp_message.delay(payload)

    # Always return 200 immediately
    return HttpResponse('OK', status=200)
```

---

#### 4.3 Add Celery worker to docker-compose.yml
**File:** `docker-compose.yml`

**Add service:**
```yaml
services:
  # ... existing services ...

  celery:
    build: .
    command: celery -A config worker -l info
    volumes:
      - .:/app
    environment:
      - DJANGO_SETTINGS_MODULE=config.settings.development
      - CELERY_BROKER_URL=redis://redis:6379/0
      - CELERY_RESULT_BACKEND=redis://redis:6379/0
    depends_on:
      - redis
      - db
```

**Verification:**
```bash
docker-compose up -d celery
docker-compose logs celery
# Should show worker ready
```

---

### Phase 5: Admin Interface & Dashboard

#### 5.1-5.2 Admin views (already created in Phase 1)
The admin views were created in `apps/conversations/admin.py` in Phase 1.

**Verification:**
```bash
python manage.py runserver
# Access http://localhost:8000/admin/conversations/
```

---

#### 5.3 Add conversation list view to dashboard (Optional)
**File:** `apps/conversations/views.py`

```python
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.utils.translation import gettext_lazy as _
from django.urls import reverse

from apps.core.views.base import BaseListView
from apps.core.views.mixins import BreadcrumbMixin, FilterMixin
from .models import Conversation, Message

class ConversationListView(
    FilterMixin,
    BreadcrumbMixin,
    LoginRequiredMixin,
    PermissionRequiredMixin,
    BaseListView
):
    model = Conversation
    template_name = 'conversations/conversation_list.html'
    context_object_name = 'conversations'
    permission_required = 'conversations.view_conversation'
    paginate_by = 25

    def get_breadcrumbs(self):
        return [
            {'label': _('Dashboard'), 'url': reverse('dashboard:home')},
            {'label': _('Conversations'), 'url': None},
        ]

    def get_queryset(self):
        return super().get_queryset().select_related('employee__user')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = _('Conversations')
        return context
```

---

### Phase 6: Testing & Documentation

#### 6.1 Write integration tests
**File:** `apps/conversations/tests/test_integration.py`

```python
import json
from unittest.mock import patch, MagicMock
from django.test import TestCase, Client
from django.urls import reverse
from apps.conversations.models import Conversation, Message

class WhatsAppIntegrationTest(TestCase):
    """Integration tests for WhatsApp webhook flow."""

    def setUp(self):
        self.client = Client()
        self.webhook_url = reverse('whatsapp:webhook')

    def test_webhook_verification(self):
        """Test webhook verification endpoint."""
        response = self.client.get(
            self.webhook_url,
            {
                'hub.mode': 'subscribe',
                'hub.verify_token': 'medshift-verify-token',
                'hub.challenge': 'test_challenge_123'
            }
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), 'test_challenge_123')

    @patch('apps.channels.whatsapp.services.WhatsAppClient')
    @patch('apps.integrations.ai_providers.claude.ClaudeProvider')
    def test_full_message_flow(self, MockClaude, MockWhatsApp):
        """Test full message processing flow."""
        # Setup mocks
        mock_claude = MockClaude.return_value
        mock_claude.is_configured.return_value = True
        mock_claude.generate_response.return_value = "Bonjour! Comment puis-je vous aider?"

        mock_whatsapp = MockWhatsApp.return_value
        mock_whatsapp.is_configured.return_value = True
        mock_whatsapp.verify_webhook_signature.return_value = True
        mock_whatsapp.send_text_message.return_value = {'messages': [{'id': 'msg123'}]}

        # Send webhook
        payload = {
            'entry': [{
                'changes': [{
                    'value': {
                        'messages': [{
                            'from': '41791234567',
                            'id': 'wamid.123',
                            'type': 'text',
                            'text': {'body': 'Bonjour'},
                            'timestamp': '1234567890'
                        }]
                    }
                }]
            }]
        }

        response = self.client.post(
            self.webhook_url,
            data=json.dumps(payload),
            content_type='application/json'
        )

        self.assertEqual(response.status_code, 200)

        # Verify conversation created
        conv = Conversation.objects.get(channel_identifier='41791234567')
        self.assertEqual(conv.channel, 'whatsapp')
        self.assertEqual(conv.language, 'fr')

        # Verify messages created
        messages = conv.messages.all()
        self.assertEqual(messages.count(), 2)  # User + Assistant
```

---

#### 6.2 Update ARCHITECTURE.md
**Add section to `docs/common/ARCHITECTURE.md`:**

```markdown
### Conversations App (`apps/conversations/`)
AI-powered conversation management for external channels.

**Models:**
- `Conversation` - Conversation session with external party
  - Channels: WhatsApp, Email, Voice
  - Status: active, closed, archived
  - Multi-language support (fr, en, de, it, es)

- `Message` - Individual message within conversation
  - Roles: user, assistant, system
  - Metadata for channel-specific data

### Channels App (`apps/channels/`)
External communication channel integrations.

**WhatsApp Integration (`apps/channels/whatsapp/`):**
- Meta WhatsApp Business API integration
- Webhook handling for incoming messages
- Celery async processing
- Signature verification

### Integrations App (`apps/integrations/`)
Third-party service integrations.

**AI Providers (`apps/integrations/ai_providers/`):**
- Claude AI (Anthropic) - Primary AI provider
- Multi-language system prompts
- Conversation context management
```

---

## Summary: Execution Order

| Phase | Step | Description | Verify |
|-------|------|-------------|--------|
| 1 | 1.1 | Create conversations app + models | `makemigrations`, `migrate` |
| 1 | 1.2 | Create channels app structure | `check` |
| 1 | 1.3 | Create integrations app structure | `check` |
| 1 | 1.4 | Update settings with new apps | `check` |
| 1 | 1.5 | Run migrations | `showmigrations` |
| 2 | 2.1 | Create AI provider base class | `check` |
| 2 | 2.2 | Create Claude API wrapper | `pip install`, `check` |
| 2 | 2.3 | Create ConversationOrchestrator | `check`, shell test |
| 3 | 3.1 | Create WhatsApp client | `check`, shell test |
| 3 | 3.2 | Create WhatsAppMessageHandler | `check` |
| 3 | 3.3 | Create webhook views | `check` |
| 3 | 3.4 | Create WhatsApp URLs | `check` |
| 3 | 3.5 | Add to main urls.py | `curl` webhook test |
| 4 | 4.1 | Configure Celery | `celery worker` |
| 4 | 4.2 | Create async tasks | update webhook |
| 4 | 4.3 | Add Celery to docker-compose | `docker-compose up celery` |
| 5 | 5.1-5.3 | Admin views (done in 1.1) | `/admin/` |
| 6 | 6.1 | Write integration tests | `pytest` |
| 6 | 6.2 | Update ARCHITECTURE.md | manual review |

---

## Tests Summary

| File | Tests |
|------|-------|
| `apps/conversations/tests/test_models.py` | 7 tests (model creation, choices, cascade, ordering) |
| `apps/conversations/tests/test_services.py` | 10 tests (orchestrator methods, mocked AI) |
| `apps/channels/whatsapp/tests/test_client.py` | 4 tests (signature, send message) |
| `apps/channels/whatsapp/tests/test_webhook.py` | 5 tests (GET/POST verification) |
| `apps/channels/whatsapp/tests/test_services.py` | 5 tests (parsing, language, handler) |
| `apps/conversations/tests/test_integration.py` | 2+ tests (full flow) |

**Total: ~33 unit/integration tests**

---

## Implementation Notes

### Completed
- [x] **Phase 1: Foundation (Models & App Structure)** - COMPLETED 2025-12-02
  - Created `apps/conversations/` with Conversation and Message models
  - Created `apps/channels/` app structure (WhatsApp integration ready)
  - Created `apps/integrations/` app structure (AI providers ready)
  - Added apps to `config/settings/base.py` INSTALLED_APPS
  - Added WhatsApp and Claude AI configuration settings
  - Generated and verified migrations (0001_initial.py)
  - All models inherit from TimeStampedModel
  - Database indexes created for performance (channel+identifier, status, updated_at)

- [x] **Phase 2: Claude AI Integration** - COMPLETED 2025-12-03
  - Created BaseAIProvider abstract class with interface for AI providers
  - Implemented ClaudeProvider using Anthropic SDK (v0.75.0)
  - Created ConversationOrchestrator service for managing AI conversations
  - Added anthropic>=0.18.0 to requirements/base.txt
  - Installed and verified anthropic package
  - Multi-language system prompts (fr, en, de, it, es) for MedAssist virtual assistant
  - Fallback responses for AI failures
  - Lazy-loading of Anthropic client for performance
  - All verification tests passed (Django checks, shell imports)

### Implementation Details - Phase 1

**Files Created:**
```
apps/conversations/
├── __init__.py
├── apps.py
├── models.py          # Conversation & Message models
├── admin.py           # Django admin configuration
├── urls.py            # URL routing (empty for now)
├── migrations/
│   ├── __init__.py
│   └── 0001_initial.py
└── tests/
    └── __init__.py

apps/channels/
├── __init__.py
├── apps.py
└── whatsapp/
    ├── __init__.py
    └── tests/
        └── __init__.py

apps/integrations/
├── __init__.py
├── apps.py
└── ai_providers/
    ├── __init__.py
    └── tests/
        └── __init__.py
```

**Configuration Changes:**
- `config/settings/base.py`:
  - Added 3 new apps to INSTALLED_APPS
  - Added WHATSAPP_* settings (PHONE_NUMBER_ID, ACCESS_TOKEN, VERIFY_TOKEN, APP_SECRET, API_VERSION)
  - Added ANTHROPIC_API_KEY, CLAUDE_MODEL, CLAUDE_MAX_TOKENS settings

**Database Schema:**
- **Conversation model:**
  - channel (whatsapp/email/voice)
  - channel_identifier (phone/email)
  - language (fr/en/de/it/es)
  - status (active/closed/archived)
  - context (JSONField for AI context)
  - employee (ForeignKey, nullable)
  - Indexes: (channel, channel_identifier), status, -updated_at

- **Message model:**
  - conversation (ForeignKey CASCADE)
  - role (user/assistant/system)
  - content (TextField)
  - metadata (JSONField)
  - Index: (conversation, created_at)

### How to Verify Phase 1
1. ✅ Run `python manage.py check` - no errors
2. ✅ Verify migrations created: `apps/conversations/migrations/0001_initial.py`
3. ⏳ Run migrations when database is available: `python manage.py migrate`
4. ⏳ Access Django admin to view Conversation/Message models

### Implementation Details - Phase 2

**Files Created:**
```
apps/integrations/ai_providers/
├── base.py              # BaseAIProvider abstract class
└── claude.py            # ClaudeProvider implementation

apps/conversations/
└── services.py          # ConversationOrchestrator service
```

**Dependencies Added:**
- `requirements/base.txt`: Added `anthropic>=0.18.0`
- Installed: anthropic==0.75.0 (with dependencies: pydantic, jiter, distro, etc.)

**Key Features Implemented:**

1. **BaseAIProvider (apps/integrations/ai_providers/base.py):**
   - Abstract interface for AI providers
   - Methods: `generate_response()`, `is_configured()`
   - Allows future integration of other AI providers (OpenAI, etc.)

2. **ClaudeProvider (apps/integrations/ai_providers/claude.py):**
   - Lazy-loaded Anthropic client (only initialized when needed)
   - Configuration from Django settings (ANTHROPIC_API_KEY, CLAUDE_MODEL, CLAUDE_MAX_TOKENS)
   - Error handling with descriptive logging
   - Support for model and max_tokens overrides

3. **ConversationOrchestrator (apps/conversations/services.py):**
   - Multi-language system prompts for MedAssist virtual assistant (5 languages)
   - Conversation lifecycle management (get_or_create, add messages)
   - Message history building (last 20 messages for context)
   - Dynamic system prompt with context injection (employee info, custom data)
   - Fallback responses when AI fails (per language)
   - Full conversation flow: user message → AI processing → assistant response

**System Prompt Design:**
- Role: MedAssist virtual assistant for Swiss medical clinic
- Instructions: polite, professional, empathetic
- Tasks: appointment scheduling, patient info collection
- Restrictions: no medical advice, refer emergencies to staff
- Data collection: name, DOB, phone, consultation reason
- Context injection: linked employee, custom conversation data

### How to Verify Phase 2
1. ✅ Run `python manage.py check` - no errors
2. ✅ Import BaseAIProvider - successful
3. ✅ Import ClaudeProvider - successful
4. ✅ Check is_configured() - returns False (no API key set)
5. ✅ Import ConversationOrchestrator - successful
6. ⏳ Test with real API key (requires ANTHROPIC_API_KEY in .env)

### User Documentation

**Configuration Required:**

To enable Claude AI integration, add the following to your `.env` file:

```bash
# Claude AI Configuration
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx  # Your Anthropic API key
CLAUDE_MODEL=claude-3-haiku-20240307     # Model to use (default: haiku)
CLAUDE_MAX_TOKENS=1024                   # Max response length (default: 1024)
```

**Available Models:**
- `claude-3-haiku-20240307` - Fast, cost-effective (recommended for chat)
- `claude-3-sonnet-20240229` - Balanced performance
- `claude-3-opus-20240229` - Most capable, slower

**Testing the Integration:**

```python
# In Django shell
from apps.conversations.models import Conversation
from apps.conversations.services import ConversationOrchestrator

# Create orchestrator
orch = ConversationOrchestrator()

# Create or get conversation
conv = orch.get_or_create_conversation(
    channel='whatsapp',
    channel_identifier='+41791234567',
    language='fr'
)

# Generate AI response
response = orch.generate_response(
    conversation=conv,
    user_message='Bonjour, je voudrais prendre rendez-vous'
)
print(response)
```

### Next Steps
- **Phase 3:** WhatsApp Integration (Meta Business API)
  - Create WhatsApp client for Meta Graph API
  - Implement webhook handling for incoming messages
  - Create WhatsAppMessageHandler service
  - Add URL routing for webhooks
  - Test webhook verification and message flow

---

## Technical Details from Implementation_Plan.md

### Database Schema

```python
# Conversation Model
class Conversation(TimeStampedModel):
    channel = models.CharField(max_length=50)  # 'whatsapp', 'email', 'voice'
    channel_identifier = models.CharField(max_length=255)  # phone, email
    language = models.CharField(max_length=5, default='fr')
    status = models.CharField(max_length=50, default='active')
    context = models.JSONField(default=dict)
    patient = models.ForeignKey('employees.Employee', null=True, on_delete=models.SET_NULL)

# Message Model
class Message(TimeStampedModel):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=50)  # 'user', 'assistant', 'system'
    content = models.TextField()
    metadata = models.JSONField(default=dict)
```

### WhatsApp Webhook Flow (Meta Business API)

```
1. User sends WhatsApp message
2. Meta POSTs to /api/whatsapp/webhook/
3. Django verifies webhook signature
4. Extract: phone_number, message_text, message_id
5. Get or create Conversation for this phone number
6. Save user Message to database
7. Call ConversationOrchestrator.generate_response()
8. Send response via Meta Graph API
9. Save assistant Message to database
```

### Meta WhatsApp Business API Setup

**Requirements:**
- Meta Business Account
- WhatsApp Business Account
- Phone number (can use test number for development)
- Access Token

**Environment Variables:**
```
WHATSAPP_PHONE_NUMBER_ID=xxx
WHATSAPP_ACCESS_TOKEN=xxx
WHATSAPP_VERIFY_TOKEN=xxx  # For webhook verification
WHATSAPP_APP_SECRET=xxx    # For signature verification
```

**API Endpoints:**
- Send message: `POST https://graph.facebook.com/v18.0/{phone_number_id}/messages`
- Webhook: Receives incoming messages from Meta

### Claude System Prompt Structure

- Role definition (virtual assistant for clinic)
- Instructions (polite, professional, empathetic)
- Required questions checklist
- New patient data collection
- Dynamic context injection (patient info, available slots)
- Language-specific prompts (FR/GE/IT/EN)
