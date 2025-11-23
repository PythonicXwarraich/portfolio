from django.contrib import admin
from .models import (
    ProjectDetail, 
    OverviewIcon, 
    KeyFeature, 
    KeyFeatureItem, 
    Screenshot, 
    ScreenshotTag, 
    Technology
)

class OverviewIconInline(admin.TabularInline):
    model = OverviewIcon
    extra = 4

class KeyFeatureItemInline(admin.TabularInline):
    model = KeyFeatureItem
    extra = 4

class KeyFeatureInline(admin.TabularInline):
    model = KeyFeature
    extra = 3

class ScreenshotTagInline(admin.TabularInline):
    model = ScreenshotTag
    extra = 2

class ScreenshotInline(admin.TabularInline):
    model = Screenshot
    extra = 3

class TechnologyInline(admin.TabularInline):
    model = Technology
    extra = 8

@admin.register(ProjectDetail)
class ProjectDetailAdmin(admin.ModelAdmin):
    list_display = ('title', 'short_description', 'live_link')
    search_fields = ('title', 'short_description')
    inlines = [
        OverviewIconInline,
        KeyFeatureInline,
        ScreenshotInline,
        TechnologyInline,
    ]

@admin.register(KeyFeature)
class KeyFeatureAdmin(admin.ModelAdmin):
    list_display = ('title', 'project')
    list_filter = ('project',)
    inlines = [KeyFeatureItemInline]

@admin.register(Screenshot)
class ScreenshotAdmin(admin.ModelAdmin):
    list_display = ('title', 'project')
    list_filter = ('project',)
    inlines = [ScreenshotTagInline]

# Register remaining models
admin.site.register(OverviewIcon)
admin.site.register(KeyFeatureItem)
admin.site.register(ScreenshotTag)
admin.site.register(Technology)