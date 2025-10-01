# Инструкции по развертыванию проекта Samarqand City Mall

## Быстрый старт

### 1. Создание виртуального окружения

```bash
cd /home/mohirbek/Projects/Samarqandmall
python3 -m venv venv
source venv/bin/activate
```

### 2. Установка зависимостей

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Настройка PostgreSQL

```bash
# Установка PostgreSQL (если не установлен)
sudo apt update
sudo apt install postgresql postgresql-contrib

# Создание базы данных
sudo -u postgres psql
```

В PostgreSQL консоли:
```sql
CREATE DATABASE tcmall_db;
CREATE USER tcmall_user WITH PASSWORD 'your_password';
ALTER ROLE tcmall_user SET client_encoding TO 'utf8';
ALTER ROLE tcmall_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE tcmall_user SET timezone TO 'Asia/Tashkent';
GRANT ALL PRIVILEGES ON DATABASE tcmall_db TO tcmall_user;
\q
```

### 4. Настройка Redis (для кэширования и Celery)

```bash
# Установка Redis
sudo apt install redis-server

# Запуск Redis
sudo systemctl start redis-server
sudo systemctl enable redis-server

# Проверка статуса
redis-cli ping
# Должен вернуть: PONG
```

### 5. Применение миграций

```bash
python manage.py makemigrations tenants
python manage.py makemigrations content
python manage.py migrate
```

### 6. Создание суперпользователя

```bash
python manage.py createsuperuser
# Введите: username, email, password
```

### 7. Создание файлов переводов

```bash
# Создание директории для переводов
mkdir -p locale

# Генерация файлов переводов
python manage.py makemessages -l en
python manage.py makemessages -l uz

# Компиляция переводов
python manage.py compilemessages
```

### 8. Сбор статических файлов

```bash
python manage.py collectstatic --noinput
```

### 9. Загрузка тестовых данных (опционально)

Создайте файл `fixtures/initial_data.json` или используйте админку для добавления данных.

### 10. Запуск сервера разработки

```bash
python manage.py runserver
```

Откройте в браузере: http://127.0.0.1:8000/

## Запуск Celery для фоновых задач

В отдельных терминальных окнах:

### Terminal 1 - Celery Worker
```bash
source venv/bin/activate
celery -A tcmall_project worker -l info
```

### Terminal 2 - Celery Beat (планировщик)
```bash
source venv/bin/activate
celery -A tcmall_project beat -l info
```

## Проверка работы системы

### 1. Доступ к админ-панели
```
http://127.0.0.1:8000/admin/
```

### 2. Основные URL проекта
- Главная: `http://127.0.0.1:8000/ru/`
- Магазины: `http://127.0.0.1:8000/ru/shops/`
- Рестораны: `http://127.0.0.1:8000/ru/restaurants/`
- Новости: `http://127.0.0.1:8000/ru/news/`
- Схема ТРЦ: `http://127.0.0.1:8000/ru/scheme/`
- Парковка: `http://127.0.0.1:8000/ru/parking/`
- Как добраться: `http://127.0.0.1:8000/ru/how2get/`

### 3. Тестирование API кинотеатра
```bash
python manage.py fetch_cinema_data
```

## Устранение возможных проблем

### Проблема: ModuleNotFoundError
**Решение:** Убедитесь, что виртуальное окружение активировано и все зависимости установлены:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Проблема: Ошибка подключения к PostgreSQL
**Решение:** Проверьте настройки в `.env` файле и убедитесь, что PostgreSQL запущен:
```bash
sudo systemctl status postgresql
```

### Проблема: Ошибка при миграциях
**Решение:** Удалите миграции и создайте заново:
```bash
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete
python manage.py makemigrations
python manage.py migrate
```

### Проблема: Статические файлы не загружаются
**Решение:** 
```bash
python manage.py collectstatic --noinput
```
Убедитесь, что в `settings.py` правильно настроены `STATIC_URL` и `STATIC_ROOT`.

### Проблема: Redis не запускается
**Решение:**
```bash
sudo systemctl start redis-server
sudo systemctl status redis-server
```

## Production развертывание

Для production среды:

1. **Изменить настройки безопасности в `.env`:**
```
DEBUG=False
SECRET_KEY=your-very-secret-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

2. **Использовать gunicorn для запуска:**
```bash
pip install gunicorn
gunicorn tcmall_project.wsgi:application --bind 0.0.0.0:8000
```

3. **Настроить Nginx как обратный прокси**

4. **Настроить SSL сертификаты (Let's Encrypt)**

5. **Настроить supervisor для автозапуска Celery**

## Полезные команды

```bash
# Создание миграций
python manage.py makemigrations

# Применение миграций
python manage.py migrate

# Создание суперпользователя
python manage.py createsuperuser

# Запуск сервера
python manage.py runserver

# Сбор статики
python manage.py collectstatic

# Очистка кэша
python manage.py shell
>>> from django.core.cache import cache
>>> cache.clear()

# Получение данных из API кинотеатра
python manage.py fetch_cinema_data

# Создание переводов
python manage.py makemessages -l en -l uz
python manage.py compilemessages
```

## Структура базы данных

### Основные таблицы:
- `tenants_category` - Категории арендаторов
- `tenants_tenant` - Арендаторы
- `tenants_tenantimage` - Галерея изображений
- `tenants_tenantpromotion` - Акции
- `content_news` - Новости
- `content_homeslider` - Слайдер главной страницы
- `content_cinemamovie` - Фильмы кинотеатра
- `content_staticpage` - Статические страницы

## Поддержка

При возникновении вопросов обращайтесь к документации Django:
- https://docs.djangoproject.com/
- https://django-modeltranslation.readthedocs.io/

---

**Успешного запуска проекта! 🚀**

