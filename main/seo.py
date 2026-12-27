"""Helpers for building absolute, canonical URLs for SEO."""

from django.conf import settings


def get_site_url(request):
    """Return the public site origin with no trailing slash."""
    if settings.SITE_URL:
        return settings.SITE_URL.rstrip('/')
    return request.build_absolute_uri('/').rstrip('/')
