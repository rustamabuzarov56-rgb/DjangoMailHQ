from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DetailView
from .models import Message
from .forms import MessageForm

class MessageListView(ListView):
    model = Message
    template_name = 'mailing_messages/message_list.html'
    context_object_name = 'mailing_messages'

class MessageDetailView(DetailView):
    model = Message
    template_name = 'mailing_messages/message_detail.html'
    context_object_name = 'mailing_message'

class MessageCreateView(CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing_messages/message_form.html'
    success_url = reverse_lazy('mailing_messages:message_list')

class MessageUpdateView(UpdateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing_messages/message_form.html'
    success_url = reverse_lazy('mailing_messages:message_list')

class MessageDeleteView(DeleteView):
    model = Message
    template_name = 'mailing_messages/message_confirm_delete.html'
    success_url = reverse_lazy('mailing_messages:message_list')
