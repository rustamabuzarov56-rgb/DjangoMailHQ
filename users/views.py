from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic.edit import CreateView
from django.views.generic import ListView
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import permission_required
from django.shortcuts import get_object_or_404, redirect
from django.core.mail import send_mail
from django.urls import reverse_lazy, reverse
from django.conf import settings
from .models import CustomUser
from .forms import CustomUserCreationForm
import secrets

class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user = form.save()
        user_group, __ = Group.objects.get_or_create(name='Users')
        user.groups.add(user_group)
        user.is_active = False
        random_key = secrets.token_hex(16)
        user.token = random_key
        token = user.token
        user.save()
        host = self.request.get_host()
        url = f'http://{host}/users/email_confirm/{token}/'
        email_subjects = 'Confirm your registration'
        message = f'Hello! Click the link to confirm your email: {url}'
        send_mail(email_subjects, message, settings.DEFAULT_FROM_EMAIL, [user.email])
        return super().form_valid(form)

def email_verification(request, token):
    user = get_object_or_404(CustomUser, token=token)
    user.is_active = True
    user.token = None
    user.save()
    return redirect(reverse('users:login'))

class UsersListView(LoginRequiredMixin, PermissionRequiredMixin ,ListView):
    model = CustomUser
    template_name = 'users/user_list.html'
    context_object_name = 'users'
    permission_required = 'users.view_customuser'

@permission_required('users.can_block_user')
def toggle_user_block(request, pk):
    user = get_object_or_404(CustomUser, pk=pk)
    if not user.is_superuser and user != request.user:
        user.is_active = not user.is_active
        user.save()
    return redirect(reverse('users:user_list'))
