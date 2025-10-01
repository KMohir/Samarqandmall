from django.views.generic import ListView, DetailView
from django.db.models import Q
from django_filters.views import FilterView
from .models import Tenant, Category


class TenantListView(ListView):
    """
    Представление списка арендаторов с фильтрацией.
    Используется для страниц: Магазины, Рестораны, Развлечения, Услуги
    """
    model = Tenant
    template_name = 'tenants/tenant_list.html'
    context_object_name = 'tenants'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = Tenant.objects.filter(is_active=True).select_related().prefetch_related('categories')
        
        # Фильтр по типу арендатора (из URL)
        tenant_type = self.kwargs.get('tenant_type')
        if tenant_type:
            queryset = queryset.filter(tenant_type=tenant_type)
        
        # Фильтр по категории (GET параметр)
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(categories__slug=category_slug)
        
        # Фильтр по этажу (GET параметр)
        floor = self.request.GET.get('floor')
        if floor:
            queryset = queryset.filter(floor=floor)
        
        # Поиск (GET параметр)
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query)
            )
        
        return queryset.distinct()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Добавляем категории для фильтрации
        tenant_type = self.kwargs.get('tenant_type')
        if tenant_type:
            context['categories'] = Category.objects.filter(
                tenants__tenant_type=tenant_type
            ).distinct()
        else:
            context['categories'] = Category.objects.all()
        
        # Добавляем список этажей
        context['floors'] = [-1, 1, 2, 3, 4]
        
        # Текущие фильтры
        context['current_category'] = self.request.GET.get('category', '')
        context['current_floor'] = self.request.GET.get('floor', '')
        context['search_query'] = self.request.GET.get('search', '')
        
        return context


class ShopListView(TenantListView):
    """Список магазинов"""
    def get_queryset(self):
        self.kwargs['tenant_type'] = Tenant.TenantType.SHOP
        return super().get_queryset()


class RestaurantListView(TenantListView):
    """Список ресторанов и кафе"""
    def get_queryset(self):
        self.kwargs['tenant_type'] = Tenant.TenantType.RESTAURANT
        return super().get_queryset()


class EntertainmentListView(TenantListView):
    """Список развлечений"""
    def get_queryset(self):
        self.kwargs['tenant_type'] = Tenant.TenantType.ENTERTAINMENT
        return super().get_queryset()


class ServiceListView(TenantListView):
    """Список услуг"""
    def get_queryset(self):
        self.kwargs['tenant_type'] = Tenant.TenantType.SERVICE
        return super().get_queryset()


class TenantDetailView(DetailView):
    """Детальная страница арендатора"""
    model = Tenant
    template_name = 'tenants/tenant_detail.html'
    context_object_name = 'tenant'
    
    def get_queryset(self):
        return Tenant.objects.filter(is_active=True).prefetch_related(
            'gallery_images', 'categories', 'promotions'
        )
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Похожие арендаторы (того же типа или из той же категории)
        tenant = self.object
        similar_tenants = Tenant.objects.filter(
            Q(tenant_type=tenant.tenant_type) |
            Q(categories__in=tenant.categories.all())
        ).exclude(id=tenant.id).distinct()[:4]
        
        context['similar_tenants'] = similar_tenants
        
        # Активные акции
        context['active_promotions'] = tenant.promotions.filter(is_active=True)
        
        return context

