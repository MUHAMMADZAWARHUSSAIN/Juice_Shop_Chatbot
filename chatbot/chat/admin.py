from django.contrib import admin
from .models import ChatSession, ChatMessage, ChatUser

@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    list_display = ['username', 'session_title']


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ['session', 'user_message', 'bot_reply']

admin.site.register(ChatUser)