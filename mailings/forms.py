from django import forms
from .models import Mailing

class MailingForm(forms.ModelForm):
    class Meta:
        model = Mailing
        fields = ['start_time', 'end_time', 'message', 'recipients']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['start_time'].widget.attrs.update({
            'class':'form-control'
        })
        self.fields['end_time'].widget.attrs.update({
            'class': 'form-control'
        })
        self.fields['message'].widget.attrs.update({
            'class':'form-control',
            'placeholder':'Введите сообщение'
        })
        self.fields['recipients'].widget.attrs.update({
            'class':'form-control'
        })