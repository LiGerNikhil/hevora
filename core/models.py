from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils import timezone


class ServiceCategory(models.Model):
    """Service categories for organizing products"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    icon = models.CharField(max_length=100, default='briefcase')
    image = models.ImageField(upload_to='service_categories/', blank=True, null=True)
    banner_image = models.ImageField(upload_to='service_categories/banners/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    show_on_homepage = models.BooleanField(default=True)
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Service Category'
        verbose_name_plural = 'Service Categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('service_category', kwargs={'slug': self.slug})


class Product(models.Model):
    """Products/Features for the products page"""
    SERVICE_CHOICES = [
        ('digital_marketing', 'Digital Marketing'),
        ('seo_optimization', 'SEO Optimization'),
        ('ivr_solutions', 'IVR Solutions'),
        ('web_development', 'Web Development'),
        ('app_development', 'App Development'),
        ('crm_development', 'CRM Development'),
        ('flutter_apps', 'Flutter Applications'),
        ('cross_platform', 'Cross Platform Applications'),
        ('ai_solutions', 'AI Solutions'),
        ('cloud_services', 'Cloud Services'),
        ('data_analytics', 'Data Analytics'),
        ('cybersecurity', 'Cybersecurity'),
    ]

    category = models.ForeignKey(ServiceCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    service_type = models.CharField(max_length=50, choices=SERVICE_CHOICES, default='web_development')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    tagline = models.CharField(max_length=300, blank=True)
    description = models.TextField()
    short_description = models.CharField(max_length=200, blank=True)
    full_description = models.TextField(blank=True, help_text='Detailed description with HTML support')
    icon = models.CharField(max_length=100, default='zap', help_text='Icon name for the product')
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    gallery_images = models.ManyToManyField('GalleryImage', blank=True, related_name='products')
    badge = models.CharField(max_length=50, blank=True, help_text='e.g., New, Popular, Beta')
    badge_color = models.CharField(max_length=20, default='primary', choices=[
        ('primary', 'Primary'),
        ('success', 'Success'),
        ('warning', 'Warning'),
        ('accent', 'Accent'),
        ('info', 'Info'),
    ])
    price_starts_at = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_large_card = models.BooleanField(default=False, help_text='Display as large card')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'slug': self.slug})


class Feature(models.Model):
    """Features displayed on the features page and homepage"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='features', blank=True, null=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=100, default='check')
    image = models.ImageField(upload_to='features/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_highlighted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Feature'
        verbose_name_plural = 'Features'

    def __str__(self):
        return self.title


class TeamMember(models.Model):
    """Team members for the about page"""
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    email = models.EmailField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    github = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Team Member'
        verbose_name_plural = 'Team Members'

    def __str__(self):
        return self.name


class Testimonial(models.Model):
    """Customer testimonials"""
    name = models.CharField(max_length=100)
    company = models.CharField(max_length=100, blank=True)
    role = models.CharField(max_length=100, blank=True)
    quote = models.TextField()
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.PositiveIntegerField(default=5, choices=[(i, i) for i in range(1, 6)])
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-is_featured', '-created_at']
        verbose_name = 'Testimonial'
        verbose_name_plural = 'Testimonials'

    def __str__(self):
        return f"{self.name} - {self.company}"


class SiteStat(models.Model):
    """Statistics displayed on the homepage"""
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=50, help_text='e.g., 500K+, 99.9%')
    suffix = models.CharField(max_length=20, blank=True)
    prefix = models.CharField(max_length=20, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Site Stat'
        verbose_name_plural = 'Site Stats'

    def __str__(self):
        return f"{self.label}: {self.prefix}{self.value}{self.suffix}"


class ContactMessage(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    ip_address = models.GenericIPAddressField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'

    def __str__(self):
        return f"{self.name} - {self.subject[:50]}"


class NewsletterSubscriber(models.Model):
    """Newsletter subscribers"""
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-subscribed_at']
        verbose_name = 'Newsletter Subscriber'
        verbose_name_plural = 'Newsletter Subscribers'

    def __str__(self):
        return self.email


class HeroSlide(models.Model):
    """Hero section slides for carousel (if needed)"""
    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True)
    background_image = models.ImageField(upload_to='hero/', blank=True, null=True)
    cta_text = models.CharField(max_length=50, default='Learn More')
    cta_link = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Hero Slide'
        verbose_name_plural = 'Hero Slides'

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    """Gallery images for showcasing products/work"""
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    description = models.TextField(blank=True)
    category = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Gallery Image'
        verbose_name_plural = 'Gallery Images'

    def __str__(self):
        return self.title


class FAQ(models.Model):
    """Frequently Asked Questions"""
    question = models.CharField(max_length=300)
    answer = models.TextField()
    category = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'question']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'

    def __str__(self):
        return self.question[:100]
