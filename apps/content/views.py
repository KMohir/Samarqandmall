from django.views.generic import TemplateView, ListView, DetailView
from django.core.cache import cache
from django.db.models import F
from .models import HomeSlider, News, NewsCategory, StaticPage, CinemaMovie, Contact
from apps.tenants.models import Tenant, Category


class HomePageView(TemplateView):
    """Главная страница ТРЦ"""
    template_name = 'content/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Слайдер
        context['slides'] = HomeSlider.objects.filter(is_active=True)
        
        # Категории арендаторов для главной страницы
        context['categories'] = Category.objects.all()[:8]
        
        # Рекомендуемые арендаторы (В комплексе)
        context['featured_tenants'] = Tenant.objects.filter(
            is_active=True, 
            is_featured=True
        )[:6]
        
        # Последние новости
        context['latest_news'] = News.objects.filter(
            is_published=True
        )[:3]
        
        # Фильмы из кинотеатра (кэшированные данные)
        context['cinema_movies'] = cache.get('cinema_movies', CinemaMovie.objects.all()[:4])
        
        # Контактная информация
        context['contacts'] = Contact.objects.filter(is_active=True)
        
        return context


class NewsListView(ListView):
    """Список новостей с фильтрацией"""
    model = News
    template_name = 'content/news_list.html'
    context_object_name = 'news_list'
    paginate_by = 9
    
    def get_queryset(self):
        queryset = News.objects.filter(is_published=True).select_related('category')
        
        # Фильтр по категории
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        # Поиск
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                title__icontains=search_query
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = NewsCategory.objects.all()
        context['current_category'] = self.request.GET.get('category', '')
        context['featured_news'] = News.objects.filter(
            is_published=True, 
            is_featured=True
        )[:3]
        return context


class NewsDetailView(DetailView):
    """Детальная страница новости"""
    model = News
    template_name = 'content/news_detail.html'
    context_object_name = 'news'
    
    def get_queryset(self):
        return News.objects.filter(is_published=True).select_related('category')
    
    def get_object(self, queryset=None):
        """Увеличиваем счетчик просмотров"""
        obj = super().get_object(queryset)
        obj.views_count = F('views_count') + 1
        obj.save(update_fields=['views_count'])
        obj.refresh_from_db()
        return obj
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Похожие новости
        news = self.object
        context['related_news'] = News.objects.filter(
            is_published=True,
            category=news.category
        ).exclude(id=news.id)[:3]
        
        return context


class SchemeView(TemplateView):
    """Интерактивная схема ТРЦ"""
    template_name = 'content/scheme.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Все арендаторы с их координатами на карте
        tenants = Tenant.objects.filter(
            is_active=True,
            map_id__isnull=False
        ).values('id', 'name', 'slug', 'floor', 'map_id', 'tenant_type')
        
        # Преобразуем в JSON для JavaScript
        import json
        context['tenants_json'] = json.dumps(list(tenants))
        
        # Подсветка конкретного магазина (из GET параметра)
        context['highlight_location'] = self.request.GET.get('location', '')
        
        # Группировка по этажам
        context['floors'] = [-1, 1, 2, 3, 4]
        
        return context


class StaticPageView(DetailView):
    """Статические страницы (О нас, Контакты и т.д.)"""
    model = StaticPage
    template_name = 'content/static_page.html'
    context_object_name = 'page'
    
    def get_queryset(self):
        return StaticPage.objects.filter(is_active=True)


class ParkingView(TemplateView):
    """Страница Парковка"""
    template_name = 'content/parking.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Тарифы парковки (можно вынести в модель или настройки)
        context['parking_rates'] = [
            {'duration': 'Первые 2 часа', 'price': 'Бесплатно'},
            {'duration': '2-4 часа', 'price': '5 000 сум'},
            {'duration': '4-6 часов', 'price': '10 000 сум'},
            {'duration': 'Более 6 часов', 'price': '15 000 сум'},
            {'duration': 'Сутки', 'price': '25 000 сум'},
        ]
        
        return context


class How2GetView(TemplateView):
    """Страница Как добраться"""
    template_name = 'content/how2get.html'

