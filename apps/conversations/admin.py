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
