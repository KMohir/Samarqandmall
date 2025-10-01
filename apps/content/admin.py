from django.contrib import admin
from django.utils.html import format_html
# from modeltranslation.admin import TranslationAdmin
from .models import HomeSlider, NewsCategory, News, StaticPage, CinemaMovie, Contact


@admin.register(HomeSlider)
class HomeSliderAdmin(admin.ModelAdmin):
    """Админ панель для слайдера главной страницы"""
    list_display = ('image_preview', 'title', 'order', 'is_active', 'created_at')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'subtitle')
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 60px;"/>', obj.image.url)
        return "-"
    image_preview.short_description = "Изображение"


@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    """Админ панель для категорий новостей"""
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    """Админ панель для новостей"""
    list_display = ('image_preview', 'title', 'category', 'publish_date', 'is_published', 'is_featured', 'views_count')
    list_filter = ('is_published', 'is_featured', 'category', 'publish_date')
    search_fields = ('title', 'short_description', 'content')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'publish_date'
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'category', 'image')
        }),
        ('Содержание', {
            'fields': ('short_description', 'content')
        }),
        ('SEO', {
            'classes': ('collapse',),
            'fields': ('meta_title', 'meta_description')
        }),
        ('Публикация', {
            'fields': ('is_published', 'is_featured', 'publish_date')
        }),
        ('Статистика', {
            'fields': ('views_count',)
        }),
    )
    
    readonly_fields = ('views_count', 'created_at', 'updated_at')
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 60px;"/>', obj.image.url)
        return "-"
    image_preview.short_description = "Изображение"


@admin.register(StaticPage)
class StaticPageAdmin(admin.ModelAdmin):
    """Админ панель для статических страниц"""
    list_display = ('title', 'slug', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'content')
        }),
        ('SEO', {
            'classes': ('collapse',),
            'fields': ('meta_title', 'meta_description')
        }),
        ('Статус', {
            'fields': ('is_active',)
        }),
    )


@admin.register(CinemaMovie)
class CinemaMovieAdmin(admin.ModelAdmin):
    """Админ панель для фильмов кинотеатра"""
    list_display = ('title', 'genre', 'duration', 'rating', 'release_date', 'fetched_at')
    list_filter = ('genre', 'release_date')
    search_fields = ('title', 'description')
    readonly_fields = ('external_id', 'fetched_at')
    
    fieldsets = (
        ('Информация о фильме', {
            'fields': ('external_id', 'title', 'description', 'poster')
        }),
        ('Детали', {
            'fields': ('duration', 'genre', 'rating', 'release_date')
        }),
        ('Сеансы', {
            'fields': ('showtimes',)
        }),
        ('Метаданные', {
            'fields': ('fetched_at',)
        }),
    )


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    """Админ панель для контактов"""
    list_display = ('type', 'label', 'value', 'order', 'is_active')
    list_filter = ('type', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('label', 'value')

