from django.contrib import admin
from .models import Message

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('email_subject', 'email_body',)
    search_fields = ('email_subject',)
