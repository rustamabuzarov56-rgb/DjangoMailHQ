from django.contrib import admin
from .models import MailingLog

@admin.register(MailingLog)
class MailingLogAdmin(admin.ModelAdmin):
    list_display = ('attempt_time', 'status', 'server_response', 'mailing')