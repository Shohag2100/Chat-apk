from django.contrib import admin
from .models import ChatMessage

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('username', 'message', 'created_at')
    search_fields = ('username', 'message')
    list_filter = ('created_at',)

