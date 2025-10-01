"""
URL configuration for tcmall_project project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

# URL без префикса языка
urlpatterns = [
    # Админка
    path('admin/', admin.site.urls),
    
    # CKEditor
    path('ckeditor/', include('ckeditor_uploader.urls')),
    
    # Переключение языков
    path('i18n/', include('django.conf.urls.i18n')),
]

# URL с префиксом языка (/ru/, /en/, /uz/)
urlpatterns += i18n_patterns(
    # Главная страница
    path('', include('apps.content.urls')),
    
    # Арендаторы
    path('', include('apps.tenants.urls')),
    
    prefix_default_language=True,
)

# Обработка медиа-файлов в режиме разработки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Кастомизация админки
admin.site.site_header = "Samarqand City Mall - Администрирование"
admin.site.site_title = "TCMall Admin"
admin.site.index_title = "Панель управления"

