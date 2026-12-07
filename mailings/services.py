from django.core.cache import cache
from .models import Mailing

from django.core.cache import cache
from .models import Mailing


def get_mailings_from_cache(user):
    key = f'mailings_list_{user.id}'
    mailings = cache.get(key)

    if mailings is not None:
        return mailings

    if user.groups.filter(name='Managers').exists() or user.is_superuser:
        mailings = list(Mailing.objects.all())
    else:
        mailings = list(Mailing.objects.filter(owner=user))

    cache.set(key, mailings, 60 * 5)
    return mailings
