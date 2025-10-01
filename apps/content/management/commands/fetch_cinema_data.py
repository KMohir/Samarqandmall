from django.core.management.base import BaseCommand
from django.conf import settings
from django.core.cache import cache
import requests
from apps.content.models import CinemaMovie
from datetime import datetime


class Command(BaseCommand):
    help = 'Получает данные о фильмах из API кинотеатра и кэширует их'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Начинаю загрузку данных о фильмах...'))
        
        try:
            # Получаем данные из API
            response = requests.get(
                settings.CINEMA_API_URL,
                timeout=10,
                headers={'Accept': 'application/json'}
            )
            response.raise_for_status()
            
            movies_data = response.json()
            
            if not movies_data:
                self.stdout.write(self.style.WARNING('API вернул пустой ответ'))
                return
            
            # Обрабатываем каждый фильм
            created_count = 0
            updated_count = 0
            
            for movie_data in movies_data:
                # Структура данных зависит от конкретного API
                # Пример обработки:
                external_id = str(movie_data.get('id', ''))
                
                if not external_id:
                    continue
                
                # Парсим дату релиза
                release_date = None
                if movie_data.get('release_date'):
                    try:
                        release_date = datetime.strptime(
                            movie_data['release_date'], 
                            '%Y-%m-%d'
                        ).date()
                    except ValueError:
                        pass
                
                # Создаем или обновляем запись
                movie, created = CinemaMovie.objects.update_or_create(
                    external_id=external_id,
                    defaults={
                        'title': movie_data.get('title', ''),
                        'description': movie_data.get('description', ''),
                        'poster': movie_data.get('poster_url', ''),
                        'duration': movie_data.get('duration'),
                        'genre': movie_data.get('genre', ''),
                        'rating': movie_data.get('rating', ''),
                        'showtimes': movie_data.get('showtimes', []),
                        'release_date': release_date,
                    }
                )
                
                if created:
                    created_count += 1
                else:
                    updated_count += 1
            
            # Кэшируем последние фильмы на 1 час
            latest_movies = CinemaMovie.objects.all()[:6]
            cache.set('cinema_movies', latest_movies, 3600)
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'Успешно загружено: {created_count} новых, {updated_count} обновлено'
                )
            )
            
        except requests.RequestException as e:
            self.stdout.write(
                self.style.ERROR(f'Ошибка при запросе к API: {str(e)}')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Неожиданная ошибка: {str(e)}')
            )

