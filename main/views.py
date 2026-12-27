from django.conf import settings
from django.shortcuts import render
from .models import Student
from .seo import get_site_url


def home(request):
    site_url = get_site_url(request)
    return render(request, 'index.html', {
        'site_url': site_url,
        'canonical_url': f'{site_url}/',
        'google_site_verification': settings.GOOGLE_SITE_VERIFICATION,
    })


def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')

        Student.objects.create(
            name=name,
            age=age,
            email=email
        )

        response = render(request, 'register.html',
                          {'message': 'Student Registered Successfully!'})
        response['X-Robots-Tag'] = 'noindex, nofollow'
        return response

    response = render(request, 'register.html')
    response['X-Robots-Tag'] = 'noindex, nofollow'
    return response


def robots_txt(request):
    response = render(request, 'robots.txt',
                      {'site_url': get_site_url(request)},
                      content_type='text/plain; charset=utf-8')
    response['Cache-Control'] = 'public, max-age=3600'
    return response


def sitemap_xml(request):
    response = render(request, 'sitemap.xml',
                      {'site_url': get_site_url(request)},
                      content_type='application/xml; charset=utf-8')
    response['Cache-Control'] = 'public, max-age=3600'
    return response


def google_verification(request):
    """Serve Google Search Console HTML ownership verification token."""
    response = render(request, 'google829d5691c651d3a0.html',
                      content_type='text/plain; charset=utf-8')
    response['Cache-Control'] = 'public, max-age=3600'
    return response
