from django.apps import AppConfig


class TenantsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.tenants'
    verbose_name = 'Управление арендаторами'
    
    def ready(self):
        # Импортируем translation для регистрации моделей
        try:
            import apps.tenants.translation  # noqa
        except ImportError:
            pass

