from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from ckeditor.fields import RichTextField


class HomeSlider(models.Model):
    """Слайдер на главной странице"""
    title = models.CharField(_("Заголовок"), max_length=200)
    subtitle = models.CharField(_("Подзаголовок"), max_length=300, blank=True)
    image = models.ImageField(_("Изображение"), upload_to='slider/')
    link = models.URLField(_("Ссылка"), blank=True)
    button_text = models.CharField(_("Текст кнопки"), max_length=50, blank=True)
    
    order = models.IntegerField(_("Порядок"), default=0)
    is_active = models.BooleanField(_("Активен"), default=True)
    
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    
    class Meta:
        verbose_name = _("Слайд")
        verbose_name_plural = _("Слайдер главной страницы")
        ordering = ['order', '-created_at']
    
    def __str__(self):
        return self.title


class NewsCategory(models.Model):
    """Категория новостей"""
    name = models.CharField(_("Название"), max_length=100, unique=True)
    slug = models.SlugField(_("URL slug"), max_length=100, unique=True)
    
    class Meta:
        verbose_name = _("Категория новостей")
        verbose_name_plural = _("Категории новостей")
        ordering = ['name']
    
    def __str__(self):
        return self.name


class News(models.Model):
    """Новости и события ТРЦ"""
    title = models.CharField(_("Заголовок"), max_length=200)
    slug = models.SlugField(_("URL slug"), max_length=200, unique=True)
    
    category = models.ForeignKey(
        NewsCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='news',
        verbose_name=_("Категория")
    )
    
    image = models.ImageField(_("Главное изображение"), upload_to='news/')
    short_description = models.TextField(_("Краткое описание"), max_length=500)
    content = RichTextField(_("Содержание"))
    
    # SEO
    meta_title = models.CharField(_("Meta Title"), max_length=200, blank=True)
    meta_description = models.TextField(_("Meta Description"), max_length=300, blank=True)
    
    # Статус
    is_published = models.BooleanField(_("Опубликовано"), default=True)
    is_featured = models.BooleanField(_("В избранном"), default=False)
    
    # Даты
    publish_date = models.DateTimeField(_("Дата публикации"))
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Дата обновления"), auto_now=True)
    
    # Счетчик просмотров
    views_count = models.IntegerField(_("Количество просмотров"), default=0)
    
    class Meta:
        verbose_name = _("Новость")
        verbose_name_plural = _("Новости")
        ordering = ['-publish_date']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('content:news_detail', kwargs={'slug': self.slug})


class StaticPage(models.Model):
    """Статические страницы (О нас, Контакты и т.д.)"""
    title = models.CharField(_("Заголовок"), max_length=200)
    slug = models.SlugField(_("URL slug"), max_length=200, unique=True)
    content = RichTextField(_("Содержание"))
    
    # SEO
    meta_title = models.CharField(_("Meta Title"), max_length=200, blank=True)
    meta_description = models.TextField(_("Meta Description"), max_length=300, blank=True)
    
    is_active = models.BooleanField(_("Активна"), default=True)
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Дата обновления"), auto_now=True)
    
    class Meta:
        verbose_name = _("Статическая страница")
        verbose_name_plural = _("Статические страницы")
        ordering = ['title']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('content:page', kwargs={'slug': self.slug})


class CinemaMovie(models.Model):
    """Фильмы из API кинотеатра (кэш)"""
    external_id = models.CharField(_("ID из API"), max_length=100, unique=True)
    title = models.CharField(_("Название"), max_length=200)
    description = models.TextField(_("Описание"), blank=True)
    poster = models.URLField(_("Постер"), blank=True)
    
    duration = models.IntegerField(_("Длительность (мин)"), null=True, blank=True)
    genre = models.CharField(_("Жанр"), max_length=100, blank=True)
    rating = models.CharField(_("Рейтинг"), max_length=10, blank=True)
    
    # Данные о сеансах в JSON
    showtimes = models.JSONField(_("Сеансы"), blank=True, null=True)
    
    # Даты
    release_date = models.DateField(_("Дата выхода"), null=True, blank=True)
    fetched_at = models.DateTimeField(_("Получено из API"), auto_now=True)
    
    class Meta:
        verbose_name = _("Фильм")
        verbose_name_plural = _("Фильмы кинотеатра")
        ordering = ['-release_date']
    
    def __str__(self):
        return self.title


class Contact(models.Model):
    """Контактная информация ТРЦ"""
    CONTACT_TYPE_CHOICES = [
        ('phone', _('Телефон')),
        ('email', _('Email')),
        ('address', _('Адрес')),
        ('social', _('Социальная сеть')),
    ]
    
    type = models.CharField(_("Тип"), max_length=20, choices=CONTACT_TYPE_CHOICES)
    label = models.CharField(_("Название"), max_length=100)
    value = models.CharField(_("Значение"), max_length=200)
    icon = models.CharField(_("Иконка (CSS класс)"), max_length=50, blank=True)
    order = models.IntegerField(_("Порядок"), default=0)
    is_active = models.BooleanField(_("Активен"), default=True)
    
    class Meta:
        verbose_name = _("Контакт")
        verbose_name_plural = _("Контакты")
        ordering = ['order', 'type']
    
    def __str__(self):
        return f"{self.get_type_display()}: {self.label}"

