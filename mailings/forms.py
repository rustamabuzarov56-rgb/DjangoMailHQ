from django import forms
from django.utils.functional import empty

from .models import Mailing

class MailingForm(forms.ModelForm):
    class Meta:
        model = Mailing
        fields = ['start_time', 'end_time', 'message', 'recipients']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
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