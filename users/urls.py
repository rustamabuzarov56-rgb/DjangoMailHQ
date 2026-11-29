from django.urls import path, reverse_lazy
from django.contrib.auth.views import (LoginView, LogoutView, PasswordResetView, PasswordResetDoneView,
                                       PasswordResetConfirmView, PasswordResetCompleteView)
from .views import RegisterView, UsersListView, toggle_user_block, email_verification


app_name = 'users'

urlpatterns = [path('register/', RegisterView.as_view(), name='register'),
    path('email_confirm/<str:token>/', email_verification, name='email_verification'),
    path('login/', LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('password_reset/', PasswordResetView.as_view(success_url=reverse_lazy('users:password_reset_done'),
                                                      template_name='users/password_reset_form.html',
                                                      email_template_name='users/password_reset_email.html'),
                                                      name='password_reset'),
    path('password_reset/done/', PasswordResetDoneView.as_view(template_name='users/password_reset_done.html'),
                                                                name='password_reset_done'),
    path('password_reset/confirm/<uidb64>/<token>/',
         PasswordResetConfirmView.as_view(success_url=reverse_lazy('users:password_reset_complete'),
                                          template_name='users/password_reset_confirm.html'),name='password_reset_confirm'),
    path('password_reset/complete/',
         PasswordResetCompleteView.as_view(template_name='users/password_reset_complete.html'), name='password_reset_complete'),
    path('list/', UsersListView.as_view(), name='user_list'),
    path('block/<int:pk>/', toggle_user_block, name='toggle_user_block')
    ]