from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from datetime import timezone
from django.utils import timezone
from django.views.generic import ListView, DetailView, TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from .models import Client
from mailings.models import Mailing
from .forms import ClientForm
from .mixins import OwnerMixin

@method_decorator(cache_page(60*5), name='dispatch')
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

class ClientDetailView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, DetailView):
    model = Client
    template_name = 'clients/client_detail.html'
    context_object_name = 'client_detail'
    permission_required = 'clients.view_client'

class ClientListView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, ListView):
    model = Client
    template_name = 'clients/client_list.html'
    context_object_name = 'client_list'
    permission_required = 'clients.view_client'

class ClientCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('clients:client_list')
    permission_required = 'clients.add_client'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class ClientUpdateView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('clients:client_list')
    permission_required = 'clients.change_client'

class ClientDeleteView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, DeleteView):
    model = Client
    template_name = 'clients/client_confirm_delete.html'
    success_url = reverse_lazy('clients:client_list')
    permission_required = 'clients.delete_clients'
