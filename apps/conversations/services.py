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
