from django.contrib import admin
from django.utils.html import format_html
# from modeltranslation.admin import TranslationAdmin
from .models import Category, Tenant, TenantImage, TenantPromotion


class TenantImageInline(admin.TabularInline):
    """Inline для управления галереей изображений арендатора"""
    model = TenantImage
    extra = 1
    fields = ('image', 'caption', 'order')


class TenantPromotionInline(admin.TabularInline):
    """Inline для управления акциями арендатора"""
    model = TenantPromotion
    extra = 0
    fields = ('title', 'start_date', 'end_date', 'is_active')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Админ панель для категорий"""
    list_display = ('name', 'slug', 'order', 'icon_preview')
    list_editable = ('order',)
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    
    def icon_preview(self, obj):
        if obj.icon:
            return format_html('<img src="{}" style="max-height: 50px;"/>', obj.icon.url)
        return "-"
    icon_preview.short_description = "Иконка"


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    """Админ панель для арендаторов с расширенными возможностями"""
    list_display = ('logo_preview', 'name', 'tenant_type', 'floor', 'phone_number', 'is_active', 'is_featured')
    list_filter = ('tenant_type', 'floor', 'is_active', 'is_featured', 'categories')
    search_fields = ('name', 'description', 'phone_number')
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ('categories',)
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'slug', 'logo', 'tenant_type', 'categories')
        }),
        ('Описание', {
            'fields': ('short_description', 'description')
        }),
        ('Расположение', {
            'fields': ('floor', 'map_id')
        }),
        ('Контакты', {
            'fields': ('phone_number', 'website', 'email', 'working_hours')
        }),
        ('SEO', {
            'classes': ('collapse',),
            'fields': ('meta_title', 'meta_description')
        }),
        ('Статус', {
            'fields': ('is_active', 'is_featured')
        }),
    )
    
    inlines = [TenantImageInline, TenantPromotionInline]
    
    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="max-height: 50px;"/>', obj.logo.url)
        return "-"
    logo_preview.short_description = "Логотип"


@admin.register(TenantImage)
class TenantImageAdmin(admin.ModelAdmin):
    """Админ панель для изображений галереи"""
    list_display = ('image_preview', 'tenant', 'caption', 'order')
    list_filter = ('tenant',)
    search_fields = ('tenant__name', 'caption')
    list_editable = ('order',)
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 80px;"/>', obj.image.url)
        return "-"
    image_preview.short_description = "Изображение"


@admin.register(TenantPromotion)
class TenantPromotionAdmin(admin.ModelAdmin):
    """Админ панель для акций"""
    list_display = ('title', 'tenant', 'start_date', 'end_date', 'discount_percentage', 'is_active')
    list_filter = ('is_active', 'start_date', 'end_date', 'tenant')
    search_fields = ('title', 'tenant__name')
    date_hierarchy = 'start_date'

