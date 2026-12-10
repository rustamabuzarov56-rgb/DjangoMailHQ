from django import forms
from .models import Message

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['email_subject', 'email_body']
        
    def __init__(self, *args, **kwargs):
        super(MessageForm, self).__init__(*args, **kwargs)
        self.fields['email_subject'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Введите тему сообщения...',
        })
        self.fields['email_body'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Введите сообщение...',
        })