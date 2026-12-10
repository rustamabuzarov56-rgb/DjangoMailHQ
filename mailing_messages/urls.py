from django.urls import path
from .views import MessageCreateView, MessageDeleteView, MessageDetailView, MessageUpdateView, MessageListView

app_name = 'mailing_messages'

urlpatterns = [
    path('detail/<int:pk>/', MessageDetailView.as_view(), name='message_detail'),
    path('list/', MessageListView.as_view(), name='message_list'),
    path('create/', MessageCreateView.as_view(), name='message_create'),
    path('update/<int:pk>/', MessageUpdateView.as_view(), name='message_update'),
    path('delete/<int:pk>/', MessageDeleteView.as_view(), name='message_delete')
]