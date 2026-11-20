from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.template.context_processors import request
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DetailView
from .models import Message
from .forms import MessageForm
from .mixins import OwnerMixin

class MessageListView(LoginRequiredMixin, OwnerMixin, ListView):
    model = Message
    template_name = 'mailing_messages/message_list.html'
    context_object_name = 'mailing_messages'

class MessageDetailView(LoginRequiredMixin, OwnerMixin, DetailView):
    model = Message
    template_name = 'mailing_messages/message_detail.html'
    context_object_name = 'mailing_message'

class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing_messages/message_form.html'
    success_url = reverse_lazy('mailing_messages:message_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class MessageUpdateView(LoginRequiredMixin, OwnerMixin, UpdateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing_messages/message_form.html'
    success_url = reverse_lazy('mailing_messages:message_list')

class MessageDeleteView(LoginRequiredMixin, OwnerMixin, DeleteView):
    model = Message
    template_name = 'mailing_messages/message_confirm_delete.html'
    success_url = reverse_lazy('mailing_messages:message_list')
