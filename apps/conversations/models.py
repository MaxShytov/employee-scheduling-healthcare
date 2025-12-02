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
