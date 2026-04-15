"""
URL configuration for landing_page project.
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('services/<slug:slug>/', views.service_category, name='service_category'),
    # Detailed service pages
    path('services/digital-marketing/', views.digital_marketing, name='digital_marketing'),
    path('services/seo-optimization/', views.seo_optimization, name='seo_optimization'),
    path('services/web-development/', views.web_development, name='web_development'),
    path('services/app-development/', views.app_development, name='app_development'),
    path('services/crm-development/', views.crm_development, name='crm_development'),
    path('services/ivr-solutions/', views.ivr_solutions, name='ivr_solutions'),
    path('services/flutter-development/', views.flutter_development, name='flutter_development'),
    path('services/cross-platform/', views.cross_platform, name='cross_platform'),
    # Partner page
    path('partner-with-us/', views.partner_with_us, name='partner_with_us'),
    path('products/', views.products, name='products'),
    path('products/<slug:slug>/', views.product_detail, name='product_detail'),
    path('features/', views.features, name='features'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('gallery/', views.gallery, name='gallery'),
    path('faq/', views.faq, name='faq'),
    path('search/', views.search, name='search'),
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
