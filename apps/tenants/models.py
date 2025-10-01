from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from ckeditor.fields import RichTextField


class Category(models.Model):
    """Категория для классификации арендаторов"""
    name = models.CharField(_("Название"), max_length=100, unique=True)
    slug = models.SlugField(_("URL slug"), max_length=100, unique=True)
    icon = models.ImageField(_("Иконка"), upload_to='categories/', blank=True, null=True)
    order = models.IntegerField(_("Порядок отображения"), default=0)
    
    class Meta:
        verbose_name = _("Категория")
        verbose_name_plural = _("Категории")
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name


class Tenant(models.Model):
    """Модель арендатора (магазин, ресторан, развлечение, услуга)"""
    
    class TenantType(models.TextChoices):
        SHOP = 'SHOP', _('Магазин')
        RESTAURANT = 'RESTAURANT', _('Ресторан/Кафе')
        ENTERTAINMENT = 'ENTERTAINMENT', _('Развлечение')
        SERVICE = 'SERVICE', _('Услуга')
    
    # Основная информация
    name = models.CharField(_("Название"), max_length=200)
    slug = models.SlugField(_("URL slug"), max_length=200, unique=True)
    description = RichTextField(_("Описание"), blank=True)
    short_description = models.TextField(_("Краткое описание"), max_length=500, blank=True)
    logo = models.ImageField(_("Логотип"), upload_to='logos/')
    
    # Классификация
    tenant_type = models.CharField(
        _("Тип арендатора"),
        max_length=20,
        choices=TenantType.choices
    )
    categories = models.ManyToManyField(
        Category, 
        related_name='tenants',
        verbose_name=_("Категории"),
        blank=True
    )
    
    # Расположение
    floor = models.IntegerField(
        _("Этаж"), 
        help_text=_("Укажите этаж: -1, 1, 2, 3, 4")
    )
    map_id = models.CharField(
        _("ID на карте"),
        max_length=50,
        unique=True,
        blank=True,
        null=True,
        help_text=_("Уникальный ID для SVG полигона на интерактивной карте")
    )
    
    # Контактная информация
    phone_number = models.CharField(_("Телефон"), max_length=20, blank=True)
    website = models.URLField(_("Веб-сайт"), blank=True)
    email = models.EmailField(_("Email"), blank=True)
    
    # Время работы (JSON формат для гибкости)
    working_hours = models.JSONField(
        _("Часы работы"), 
        blank=True, 
        null=True,
        help_text=_('Формат: {"monday": "10:00-22:00", "tuesday": "10:00-22:00", ...}')
    )
    
    # SEO и дополнительно
    meta_title = models.CharField(_("Meta Title"), max_length=200, blank=True)
    meta_description = models.TextField(_("Meta Description"), max_length=300, blank=True)
    
    # Статус и даты
    is_active = models.BooleanField(_("Активен"), default=True)
    is_featured = models.BooleanField(_("Рекомендуемый"), default=False)
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Дата обновления"), auto_now=True)
    
    class Meta:
        verbose_name = _("Арендатор")
        verbose_name_plural = _("Арендаторы")
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        """Возвращает URL для детальной страницы арендатора"""
        type_urls = {
            'SHOP': 'tenants:shop_detail',
            'RESTAURANT': 'tenants:restaurant_detail',
            'ENTERTAINMENT': 'tenants:entertainment_detail',
            'SERVICE': 'tenants:service_detail',
        }
        return reverse(type_urls.get(self.tenant_type, 'tenants:tenant_detail'), kwargs={'slug': self.slug})


class TenantImage(models.Model):
    """Галерея изображений для арендатора"""
    tenant = models.ForeignKey(
        Tenant, 
        related_name='gallery_images', 
        on_delete=models.CASCADE,
        verbose_name=_("Арендатор")
    )
    image = models.ImageField(_("Изображение"), upload_to='gallery/')
    caption = models.CharField(_("Подпись"), max_length=255, blank=True)
    order = models.IntegerField(_("Порядок"), default=0)
    
    class Meta:
        verbose_name = _("Изображение галереи")
        verbose_name_plural = _("Изображения галереи")
        ordering = ['order', '-id']
    
    def __str__(self):
        return f"{self.tenant.name} - Изображение {self.id}"


class TenantPromotion(models.Model):
    """Акции и специальные предложения арендаторов"""
    tenant = models.ForeignKey(
        Tenant,
        related_name='promotions',
        on_delete=models.CASCADE,
        verbose_name=_("Арендатор")
    )
    title = models.CharField(_("Название акции"), max_length=200)
    description = RichTextField(_("Описание"))
    image = models.ImageField(_("Изображение"), upload_to='promotions/')
    discount_percentage = models.IntegerField(_("Процент скидки"), blank=True, null=True)
    
    start_date = models.DateField(_("Дата начала"))
    end_date = models.DateField(_("Дата окончания"))
    
    is_active = models.BooleanField(_("Активна"), default=True)
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    
    class Meta:
        verbose_name = _("Акция")
        verbose_name_plural = _("Акции")
        ordering = ['-start_date']
    
    def __str__(self):
        return f"{self.tenant.name} - {self.title}"

