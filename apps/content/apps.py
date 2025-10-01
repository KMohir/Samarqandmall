from django.apps import AppConfig


class ContentConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.content'
    verbose_name = 'Управление контентом'
    
    def ready(self):
        # Импортируем translation для регистрации моделей
        try:
            import apps.content.translation  # noqa
        except ImportError:
            pass

