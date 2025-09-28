from django.urls import reverse
from django.conf import settings


def navbar_links(request):
    nav_links = [
        {'url': reverse('core:index'), 'name': 'Home'},
        {'url': reverse('accounts:login'), 'name': 'Login', 'auth': False},
    ]
    return {
        'NAV_LINKS': nav_links
    }


def config(request):
    configs = {
        "DIR": settings.DIRECTION,
    }
    return {
        "CONFIG": configs
    }