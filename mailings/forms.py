from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.utils.functional import empty
from mailing_messages.models import Message
from clients.models import Client

from .models import Mailing

class MailingForm(forms.ModelForm):
    class Meta:
        model = Mailing
        fields = ['start_time', 'end_time', 'message', 'recipients']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)

        super().__init__(*args, **kwargs)
        if user:
            self.fields['message'].queryset = Message.objects.filter(owner=user)
            self.fields['recipients'].queryset = Client.objects.filter(owner=user)

        self.fields['start_time'].widget=forms.DateTimeInput(
            format='%Y-%m-%dT%H:%m',
            attrs={
            'class':'form-control',
            'type': 'datetime-local'
        })
        self.fields['end_time'].widget=forms.DateTimeInput(
            format='%Y-%m-%dT%H:%m',
            attrs={
            'class': 'form-control',
            'type': 'datetime-local'
        })
        self.fields['message'].empty_label='Выберите сообщение из списка'
        self.fields['message'].widget.attrs.update({
            'class':'form-control'
        })
        self.fields['recipients'].widget.attrs.update({
            'class':'form-control'
        })

    def clean(self):
        current_time = timezone.now()
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')

        if start_time and start_time < current_time:
            raise ValidationError ('Дата начала не может быть в прошлом')
        elif start_time and end_time and end_time <= start_time :
            raise ValidationError ('Дата окончания должна быть позже даты начала')
        return cleaned_data
