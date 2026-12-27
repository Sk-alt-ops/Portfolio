from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),
]
