from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, TemplateView
from django.http import JsonResponse
from django.contrib import messages
from django.db.models import Q
from .models import (
    ServiceCategory, Product, Feature, TeamMember, Testimonial,
    SiteStat, ContactMessage, NewsletterSubscriber,
    HeroSlide, GalleryImage, FAQ
)


def home(request):
    """Homepage view with all necessary context"""
    context = {
        'title': 'Hevora.tech - Future Technology Solutions',
        'stats': SiteStat.objects.filter(is_active=True)[:4],
        'featured_products': Product.objects.filter(
            is_featured=True, is_active=True
        ).order_by('order')[:6],
        'service_categories': ServiceCategory.objects.filter(
            is_active=True, show_on_homepage=True
        ).order_by('order')[:7],
        'features': Feature.objects.filter(
            is_active=True, is_highlighted=True
        ).order_by('order')[:6],
        'testimonials': Testimonial.objects.filter(
            is_active=True, is_featured=True
        )[:3],
        'hero_slides': HeroSlide.objects.filter(is_active=True)[:1],
    }
    return render(request, 'pages/home.html', context)


def services(request):
    """All services listing page"""
    context = {
        'title': 'Our Services - Hevora.tech',
        'categories': ServiceCategory.objects.filter(is_active=True).order_by('order'),
        'featured_products': Product.objects.filter(
            is_featured=True, is_active=True
        ).order_by('order')[:6],
    }
    return render(request, 'pages/services.html', context)


def service_category(request, slug):
    """Individual service category page with parallax storytelling"""
    category = get_object_or_404(ServiceCategory, slug=slug, is_active=True)
    products = category.products.filter(is_active=True).order_by('order')
    
    context = {
        'title': f'{category.name} - Hevora.tech',
        'meta_description': category.meta_description or category.description[:160],
        'category': category,
        'products': products,
        'related_categories': ServiceCategory.objects.filter(
            is_active=True
        ).exclude(id=category.id)[:4],
    }
    return render(request, 'pages/service_category.html', context)


def digital_marketing(request):
    """Detailed Digital Marketing service page"""
    context = {
        'title': 'Digital Marketing Services - Hevora.tech',
        'meta_description': 'Transform your brand with comprehensive digital marketing services.',
    }
    return render(request, 'pages/services/digital_marketing.html', context)


def seo_optimization(request):
    """Detailed SEO Optimization service page"""
    context = {
        'title': 'SEO Optimization Services - Hevora.tech',
        'meta_description': 'Dominate search rankings with comprehensive SEO strategies.',
    }
    return render(request, 'pages/services/seo.html', context)


def web_development(request):
    """Detailed Web Development service page"""
    context = {
        'title': 'Web Development Services - Hevora.tech',
        'meta_description': 'Custom web development using React, Django, Node.js.',
    }
    return render(request, 'pages/services/web_development.html', context)


def app_development(request):
    """Detailed App Development service page"""
    context = {
        'title': 'Mobile App Development - Hevora.tech',
        'meta_description': 'Native iOS & Android app development services.',
    }
    return render(request, 'pages/services/app_development.html', context)


def crm_development(request):
    """Detailed CRM Development service page"""
    context = {
        'title': 'CRM Development - Hevora.tech',
        'meta_description': 'Custom CRM development tailored to your business.',
    }
    return render(request, 'pages/services/crm_development.html', context)


def ivr_solutions(request):
    """Detailed IVR Solutions service page"""
    context = {
        'title': 'IVR Solutions - Hevora.tech',
        'meta_description': 'Intelligent Voice Response systems for seamless customer interactions.',
    }
    return render(request, 'pages/services/ivr_solutions.html', context)


def flutter_development(request):
    """Detailed Flutter Development service page"""
    context = {
        'title': 'Flutter Development - Hevora.tech',
        'meta_description': 'Cross-platform mobile apps with Flutter framework.',
    }
    return render(request, 'pages/services/flutter_development.html', context)


def cross_platform(request):
    """Detailed Cross-Platform Development service page"""
    context = {
        'title': 'Cross-Platform Development - Hevora.tech',
        'meta_description': 'React Native cross-platform app development services.',
    }
    return render(request, 'pages/services/cross_platform.html', context)


def partner_with_us(request):
    """Partner With Us page - comprehensive business partnership"""
    context = {
        'title': 'Partner With Us - Hevora.tech',
        'meta_description': 'Partner with Hevora to build, manage, and grow your business. We handle development, SEO, marketing, and operations.',
    }
    return render(request, 'pages/partner_with_us.html', context)


def products(request):
    """Products listing page"""
    context = {
        'title': 'Products - Hevora.tech',
        'products': Product.objects.filter(is_active=True).order_by('order'),
        'featured_product': Product.objects.filter(
            is_featured=True, is_active=True
        ).first(),
    }
    return render(request, 'pages/products.html', context)


def product_detail(request, slug):
    """Individual product detail page"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    context = {
        'title': f'{product.name} - Hevora.tech',
        'product': product,
        'related_products': Product.objects.filter(
            is_active=True
        ).exclude(id=product.id)[:3],
    }
    return render(request, 'pages/product_detail.html', context)


def features(request):
    """Features overview page"""
    context = {
        'title': 'Features - Hevora.tech',
        'features': Feature.objects.filter(is_active=True).order_by('order'),
        'products': Product.objects.filter(is_active=True).order_by('order'),
    }
    return render(request, 'pages/features.html', context)


def about(request):
    """About page with team and company info"""
    context = {
        'title': 'About Us - Hevora.tech',
        'team_members': TeamMember.objects.filter(is_active=True).order_by('order'),
        'stats': SiteStat.objects.filter(is_active=True)[:4],
        'testimonials': Testimonial.objects.filter(is_active=True)[:4],
    }
    return render(request, 'pages/about.html', context)


def contact(request):
    """Contact page with form"""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()
        
        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message,
                ip_address=get_client_ip(request)
            )
            messages.success(request, 'Thank you for your message. We will get back to you soon!')
            return redirect('contact')
        else:
            messages.error(request, 'Please fill in all fields.')
    
    context = {
        'title': 'Contact Us - Hevora.tech',
        'faqs': FAQ.objects.filter(is_active=True).order_by('order')[:5],
    }
    return render(request, 'pages/contact.html', context)


def gallery(request):
    """Gallery page"""
    context = {
        'title': 'Gallery - Hevora.tech',
        'images': GalleryImage.objects.filter(is_active=True).order_by('order'),
        'featured_images': GalleryImage.objects.filter(
            is_active=True, is_featured=True
        )[:6],
    }
    return render(request, 'pages/gallery.html', context)


def faq(request):
    """FAQ page"""
    faqs = FAQ.objects.filter(is_active=True).order_by('order')
    categories = faqs.values_list('category', flat=True).distinct()
    
    context = {
        'title': 'FAQ - Hevora.tech',
        'faqs': faqs,
        'categories': categories,
    }
    return render(request, 'pages/faq.html', context)


def newsletter_subscribe(request):
    """AJAX endpoint for newsletter subscription"""
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        name = request.POST.get('name', '').strip()
        
        if email:
            subscriber, created = NewsletterSubscriber.objects.get_or_create(
                email=email,
                defaults={'name': name, 'is_active': True}
            )
            if created:
                return JsonResponse({
                    'success': True,
                    'message': 'Thank you for subscribing!'
                })
            else:
                return JsonResponse({
                    'success': False,
                    'message': 'You are already subscribed.'
                })
        else:
            return JsonResponse({
                'success': False,
                'message': 'Please provide a valid email address.'
            })
    
    return JsonResponse({
        'success': False,
        'message': 'Invalid request method.'
    })


def search(request):
    """Search functionality"""
    query = request.GET.get('q', '').strip()
    results = {'products': [], 'features': []}
    
    if query:
        results['products'] = Product.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query),
            is_active=True
        )[:10]
        results['features'] = Feature.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query),
            is_active=True
        )[:10]
    
    context = {
        'title': f'Search: {query} - Hevora.tech' if query else 'Search - Hevora.tech',
        'query': query,
        'results': results,
        'total_results': len(results['products']) + len(results['features']),
    }
    return render(request, 'pages/search.html', context)


def get_client_ip(request):
    """Helper to get client IP address"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


# Class-based views for potential future expansion
class ProductListView(ListView):
    model = Product
    template_name = 'pages/products.html'
    context_object_name = 'products'
    queryset = Product.objects.filter(is_active=True).order_by('order')


class ProductDetailView(DetailView):
    model = Product
    template_name = 'pages/product_detail.html'
    context_object_name = 'product'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return Product.objects.filter(is_active=True)
