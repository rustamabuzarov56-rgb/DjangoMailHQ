from django.db import models
from django.conf import settings

class Message(models.Model):
    email_subject = models.CharField(max_length=150, verbose_name='Тема письма')
    email_body = models.TextField(verbose_name='Тело письма')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return self.email_subject

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['email_subject']
