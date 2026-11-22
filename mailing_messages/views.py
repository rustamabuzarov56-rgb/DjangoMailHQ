from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.template.context_processors import request
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DetailView
from .models import Message
from .forms import MessageForm
from .mixins import OwnerMixin

class MessageListView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, ListView):
    model = Message
    template_name = 'mailing_messages/message_list.html'
    context_object_name = 'mailing_messages'
    permission_required = 'mailing_messages.view_message'

class MessageDetailView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, DetailView):
    model = Message
    template_name = 'mailing_messages/message_detail.html'
    context_object_name = 'mailing_message'
    permission_required = 'mailing_messages.view_message'

class MessageCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing_messages/message_form.html'
    success_url = reverse_lazy('mailing_messages:message_list')
    permission_required = 'mailing_messages.add_message'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class MessageUpdateView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, UpdateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing_messages/message_form.html'
    success_url = reverse_lazy('mailing_messages:message_list')
    permission_required = 'mailing_messages.change_message'

class MessageDeleteView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, DeleteView):
    model = Message
    template_name = 'mailing_messages/message_confirm_delete.html'
    success_url = reverse_lazy('mailing_messages:message_list')
    permission_required = 'mailing_messages.delete_message'
