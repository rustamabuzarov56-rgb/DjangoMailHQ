from django.urls import path
from .views import (MailingListView, MailingCreateView, MailingDeleteView, MailingUpdateView,
                    MailingDetailView, MailingStatisticsView, disable_mailing)

app_name = 'mailings'

urlpatterns = [
    path('detail/<int:pk>/', MailingDetailView.as_view(), name='mailing_detail'),
    path('list/', MailingListView.as_view(), name='mailing_list'),
    path('create/', MailingCreateView.as_view(), name='mailing_create'),
    path('update/<int:pk>/', MailingUpdateView.as_view(), name='mailing_update'),
    path('delete/<int:pk>/', MailingDeleteView.as_view(), name='mailing_delete'),
    path('disable/<int:pk>/', disable_mailing, name='disable_mailing'),
    path('statistics/', MailingStatisticsView.as_view(), name='statistics')
]