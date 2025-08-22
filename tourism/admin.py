from django.contrib import admin
from .models import Attraction, WildlifeSpecies, CulturalEvent, LocalCuisine, HistorySection, Personality, FutureDevelopment

class AttractionAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'featured', 'created_at')
    list_filter = ('category', 'featured')
    search_fields = ('name', 'location')
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        (None, {
            'fields': ('name', 'name_bn', 'slug', 'description', 'description_bn')
        }),
        ('Location', {
            'fields': ('location', 'latitude', 'longitude')
        }),
        ('Metadata', {
            'fields': ('category', 'featured', 'image')
        }),
    )

class WildlifeAdmin(admin.ModelAdmin):
    list_display = ('name', 'scientific_name', 'conservation_status', 'featured')
    list_filter = ('conservation_status', 'featured')
    search_fields = ('name', 'scientific_name')
    fieldsets = (
        (None, {
            'fields': ('name', 'name_bn', 'scientific_name')
        }),
        ('Description', {
            'fields': ('description', 'description_bn')
        }),
        ('Details', {
            'fields': ('conservation_status', 'habitat', 'best_season', 'safety_notes')
        }),
        ('Metadata', {
            'fields': ('featured', 'image')
        }),
    )

class CulturalEventAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'location', 'featured')
    list_filter = ('featured',)
    search_fields = ('name', 'location')
    date_hierarchy = 'date'
    fieldsets = (
        (None, {
            'fields': ('name', 'name_bn', 'date', 'location')
        }),
        ('Description', {
            'fields': ('description', 'description_bn')
        }),
        ('Metadata', {
            'fields': ('featured', 'image')
        }),
    )

class LocalCuisineAdmin(admin.ModelAdmin):
    list_display = ('name', 'spicy_level', 'featured')
    list_filter = ('spicy_level', 'featured')
    search_fields = ('name', 'ingredients')
    fieldsets = (
        (None, {
            'fields': ('name', 'name_bn')
        }),
        ('Description', {
            'fields': ('description', 'description_bn')
        }),
        ('Details', {
            'fields': ('ingredients', 'best_places', 'spicy_level')
        }),
        ('Metadata', {
            'fields': ('featured', 'image')
        }),
    )
    

##22/6/25
admin.register(HistorySection)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    ordering = ('order',)

admin.register(Personality)
class PersonalityAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')
    list_filter = ('category',)

admin.register(FutureDevelopment)
class FutureAdmin(admin.ModelAdmin):
    list_display = ('title', 'expected_year')
    ordering = ('expected_year',)

admin.site.register(Attraction, AttractionAdmin)
admin.site.register(WildlifeSpecies, WildlifeAdmin)
admin.site.register(CulturalEvent, CulturalEventAdmin)
admin.site.register(LocalCuisine, LocalCuisineAdmin)

##22/6/25
admin.site.register(HistorySection, HistoryAdmin)
admin.site.register(Personality, PersonalityAdmin)
admin.site.register(FutureDevelopment, FutureAdmin)