from django.db import models
from django.utils import timezone
from django.utils.text import slugify

class Attraction(models.Model):
    CATEGORY_CHOICES = [
        ('historical', 'Historical'),
        ('natural', 'Natural'),
        ('religious', 'Religious'),
        ('cultural', 'Cultural'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=100)
    name_bn = models.CharField(max_length=100, verbose_name="Name (Bengali)")
    description = models.TextField()
    description_bn = models.TextField(verbose_name="Description (Bengali)")
    location = models.CharField(max_length=200)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    featured = models.BooleanField(default=False)
    image = models.ImageField(upload_to='attractions/', null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    slug = models.SlugField(unique=True, blank=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class WildlifeSpecies(models.Model):
    CONSERVATION_STATUS = [
        ('lc', 'Least Concern'),
        ('nt', 'Near Threatened'),
        ('vu', 'Vulnerable'),
        ('en', 'Endangered'),
        ('cr', 'Critically Endangered'),
    ]
    
    name = models.CharField(max_length=100)
    name_bn = models.CharField(max_length=100, verbose_name="Name (Bengali)")
    scientific_name = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    description_bn = models.TextField(verbose_name="Description (Bengali)")
    conservation_status = models.CharField(
        max_length=2, 
        choices=CONSERVATION_STATUS, 
        blank=True
    )
    habitat = models.CharField(max_length=200, blank=True)
    best_season = models.CharField(max_length=100, blank=True)
    safety_notes = models.TextField(blank=True)
    featured = models.BooleanField(default=False)
    image = models.ImageField(upload_to='wildlife/', null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

class CulturalEvent(models.Model):
    name = models.CharField(max_length=100)
    name_bn = models.CharField(max_length=100, verbose_name="Name (Bengali)")
    description = models.TextField()
    description_bn = models.TextField(verbose_name="Description (Bengali)")
    date = models.DateField()
    location = models.CharField(max_length=200)
    featured = models.BooleanField(default=False)
    image = models.ImageField(upload_to='events/', null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

class LocalCuisine(models.Model):
    SPICY_LEVELS = [
        ('mild', 'Mild'),
        ('medium', 'Medium'),
        ('hot', 'Hot'),
        ('extreme', 'Extreme'),
    ]
    
    name = models.CharField(max_length=100)
    name_bn = models.CharField(max_length=100, verbose_name="Name (Bengali)")
    description = models.TextField()
    description_bn = models.TextField(verbose_name="Description (Bengali)")
    ingredients = models.TextField(blank=True)
    best_places = models.CharField(max_length=200, blank=True)
    spicy_level = models.CharField(max_length=10, choices=SPICY_LEVELS, blank=True)
    featured = models.BooleanField(default=False)
    image = models.ImageField(upload_to='cuisine/', null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
 
 ##22/6/25   
class HistorySection(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='history/', blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        
class Personality(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    image = models.ImageField(upload_to='personalities/')
    category = models.CharField(max_length=50, choices=[
        ('historical', 'Historical Figure'),
        ('cultural', 'Cultural Icon'),
        ('modern', 'Modern Influencer')
    ])

class FutureDevelopment(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='future/', blank=True)
    expected_year = models.PositiveIntegerField()
    