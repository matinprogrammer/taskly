from django.urls import reverse


def navbar_links(request):
    nav_links = [
        {'url': reverse('core:index'), 'name': 'Home'},
    ]
    return {
        'NAV_LINKS': nav_links
    }

