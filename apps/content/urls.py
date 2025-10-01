from django.urls import path
from . import views

app_name = 'content'

urlpatterns = [
    # Главная страница
    path('', views.HomePageView.as_view(), name='home'),
    
    # Новости
    path('news/', views.NewsListView.as_view(), name='news_list'),
    path('news/<slug:slug>/', views.NewsDetailView.as_view(), name='news_detail'),
    
    # Информационные страницы
    path('scheme/', views.SchemeView.as_view(), name='scheme'),
    path('parking/', views.ParkingView.as_view(), name='parking'),
    path('how2get/', views.How2GetView.as_view(), name='how2get'),
    
    # Статические страницы
    path('page/<slug:slug>/', views.StaticPageView.as_view(), name='page'),
]

