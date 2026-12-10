from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.decorators import permission_required
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from django.conf import settings
from django.urls import reverse_lazy, reverse
from django.core.mail import send_mail
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import DetailView, ListView, TemplateView
from .forms import MailingForm
from .models import Mailing, MailingLog
from .mixins import OwnerMixin
from django.core.cache import cache
from .services import get_mailings_from_cache

class MailingListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Mailing
    template_name = 'mailings/mailing_list.html'
    context_object_name = 'mailings'
    permission_required = 'mailings.view_mailing'

    def get_queryset(self):
        return get_mailings_from_cache(self.request.user)

class MailingDetailView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, DetailView):
    model = Mailing
    template_name = 'mailings/mailing_detail.html'
    context_object_name = 'mailing'
    permission_required = 'mailings.view_mailing'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        obj.update_status()
        return obj

    def post(self, request, *args, **kwargs):
        mailing = self.get_object()
        current_time = timezone.now()
        email_subject = mailing.message.email_subject
        email_body = mailing.message.email_body
        recipients = mailing.recipients.all()

        if current_time < mailing.start_time or mailing.end_time < current_time:
            messages.error(request, 'Время рассылки еще не наступило!')
            return redirect('mailings:mailing_detail', pk=mailing.pk)

        for recipient in recipients:
            try:
                send_mail(email_subject, email_body, settings.DEFAULT_FROM_EMAIL, [recipient.email])
                MailingLog.objects.create(mailing=mailing,
                                          attempt_time=current_time,
                                          status='Успешно.',
                                          server_response='Письмо успешно отправлено.')
            except Exception as e:
                MailingLog.objects.create(mailing=mailing,
                                          attempt_time=current_time,
                                          status='Не успешно.',
                                          server_response=f'Произошла ошибка: {e}.')
        messages.success(request, 'Рассылка успешно выполнена!')
        return redirect('mailings:mailing_detail', pk=mailing.pk)



class MailingCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Mailing
    form_class = MailingForm
    template_name = 'mailings/mailing_form.html'
    success_url = reverse_lazy('mailings:mailing_list')
    permission_required = 'mailings.add_mailing'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        cache.delete(f'mailings_list_{self.request.user.id}')
        return super().form_valid(form)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

class MailingUpdateView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, UpdateView):
    model = Mailing
    form_class = MailingForm
    template_name = 'mailings/mailing_form.html'
    success_url = reverse_lazy('mailings:mailing_list')
    permission_required = 'mailings.change_mailing'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

class MailingDeleteView(LoginRequiredMixin, PermissionRequiredMixin, OwnerMixin, DeleteView):
    model = Mailing
    template_name = 'mailings/mailing_confirm_delete.html'
    success_url = reverse_lazy('mailings:mailing_list')
    permission_required = 'mailings.delete_mailing'

@permission_required('mailings.can_disable_mailing')
def disable_mailing(request, pk):
    mailing = get_object_or_404(Mailing, pk=pk)
    mailing.status = 'Завершена.'
    mailing.save()
    return redirect(reverse('mailings:mailing_detail', args=[pk]))

class MailingStatisticsView(LoginRequiredMixin, PermissionRequiredMixin, TemplateView):
    template_name = 'mailings/statistics.html'
    permission_required = 'mailings.can_view_statistics'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['total_mailings'] = Mailing.objects.filter(owner=user).count()
        context['successful_attempts'] = MailingLog.objects.filter(mailing__owner=user, status='Успешно.').count()
        context['failed_attempts'] = MailingLog.objects.filter(mailing__owner=user, status='Не успешно.').count()
        context['logs'] = MailingLog.objects.filter(mailing__owner=user).order_by('-attempt_time')
        return context