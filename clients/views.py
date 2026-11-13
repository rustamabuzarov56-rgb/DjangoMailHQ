from datetime import timezone

from django.shortcuts import render
from django.utils import timezone
from django.views.generic import ListView, DetailView, View, TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Client
from mailings.models import Mailing
from .forms import ClientForm

class HomeView(TemplateView):
    template_name = 'clients/home.html'
    def get_context_data(self, **kwargs):
        current_time = timezone.now()
        context = super().get_context_data(**kwargs)
        context['total_mailings'] = Mailing.objects.count()
        context['active_mailings'] = Mailing.objects.filter(status='Запущена.',
                                                            start_time__lte=current_time,
                                                            end_time__gte=current_time).count()
        context['unique_clients'] = Client.objects.count()
        return context

class ClientDetailView(DetailView):
    model = Client
    template_name = 'clients/client_detail.html'
    context_object_name = 'client_detail'

class ClientListView(ListView):
    model = Client
    template_name = 'clients/client_list.html'
    context_object_name = 'client_list'

class ClientCreateView(CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('clients:client_list')

class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('clients:client_list')

class ClientDeleteView(DeleteView):
    model = Client
    form_class = ClientForm
    template_name = 'clients/client_confirm_delete.html'
    success_url = reverse_lazy('clients:client_list')
