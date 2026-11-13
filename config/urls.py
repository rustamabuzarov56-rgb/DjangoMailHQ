from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from clients.views import HomeView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view(), name='home'),
    path('clients/', include('clients.urls', namespace='clients')),
    path('mailing_messages/', include('mailing_messages.urls', namespace='mailing_messages')),
    path('mailings/', include('mailings.urls', namespace='mailings')),
]
