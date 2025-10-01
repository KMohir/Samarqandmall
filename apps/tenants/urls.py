from django.urls import path
from . import views

app_name = 'tenants'

urlpatterns = [
    # Списки арендаторов
    path('shops/', views.ShopListView.as_view(), name='shop_list'),
    path('restaurants/', views.RestaurantListView.as_view(), name='restaurant_list'),
    path('entertainment/', views.EntertainmentListView.as_view(), name='entertainment_list'),
    path('services/', views.ServiceListView.as_view(), name='service_list'),
    
    # Детальные страницы
    path('shops/<slug:slug>/', views.TenantDetailView.as_view(), name='shop_detail'),
    path('restaurants/<slug:slug>/', views.TenantDetailView.as_view(), name='restaurant_detail'),
    path('entertainment/<slug:slug>/', views.TenantDetailView.as_view(), name='entertainment_detail'),
    path('services/<slug:slug>/', views.TenantDetailView.as_view(), name='service_detail'),
    
    # Общая детальная страница
    path('tenant/<slug:slug>/', views.TenantDetailView.as_view(), name='tenant_detail'),
]

