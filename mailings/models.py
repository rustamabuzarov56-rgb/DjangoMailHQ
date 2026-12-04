from django.db import models
from django.utils import timezone
from django.conf import settings
from clients.models import Client
from mailing_messages.models import Message

class Mailing(models.Model):
    start_time = models.DateTimeField(verbose_name='Дата и время начала отправки')
    end_time = models.DateTimeField(verbose_name='Дата и время окончания отправки')
    status = models.CharField(max_length=20, default='Создана.', verbose_name='Статус')
    message = models.ForeignKey(Message, on_delete=models.CASCADE, verbose_name='Сообщение')
    recipients = models.ManyToManyField(Client, verbose_name='Получатели рассылки')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, blank=True, null=True)

    def update_status(self):
        old_status = self.status
        current_time = timezone.now()
        if current_time < self.start_time:
            self.status = 'Создана.'
        elif self.start_time <= current_time <= self.end_time:
            self.status = 'Запущена.'
        else:
            self.status = 'Завершена.'
        if old_status != self.status:
            self.save()

    def __str__(self):
        return f'Рассылка №{self.pk} (Тема: {self.message.email_subject}).'

    class Meta:
        verbose_name = 'Рассылка.'
        verbose_name_plural = 'Рассылки.'
        ordering = ['start_time',]

        permissions = [('can_view_statistics', 'Просмотр статистики по своим рассылкам'),
                       ('can_disable_mailing', 'Может отключать рассылки')]

class MailingLog(models.Model):
    mailing = models.ForeignKey(Mailing, on_delete=models.CASCADE, verbose_name='Рассылка')
    attempt_time = models.DateTimeField(auto_now_add=True, verbose_name='Дата и время попытки')
    status = models.CharField(max_length=50, default='Не успешно.',verbose_name='Статус')
    server_response = models.TextField(verbose_name='Ответ почтового сервера')

    def __str__(self):
        return f'Попытка {self.mailing} — {self.status} ({self.attempt_time})'


    class Meta:
        verbose_name = 'Попытка рассылки'
        verbose_name_plural = 'Попытки рассылки'
        ordering = ['-attempt_time']