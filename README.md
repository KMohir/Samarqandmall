# Samarqand City Mall - Django Project

Клон веб-сайта торгово-развлекательного центра Samarqand City Mall, реализованный на Django/Python.

## 📋 Описание

Это полнофункциональный веб-сайт ТРЦ с административной панелью для управления контентом, включающий:

- Каталог арендаторов (магазины, рестораны, развлечения, услуги)
- Систему новостей и событий
- Интерактивную схему торгового центра
- Интеграцию с API кинотеатра
- Многоязычность (русский, английский, узбекский)
- Административную панель Django

## 🛠 Технологический стек

- **Backend**: Django 5.0.6
- **Database**: PostgreSQL
- **Cache**: Redis
- **Task Queue**: Celery
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Translation**: django-modeltranslation

## 📦 Установка и запуск

### Предварительные требования

- Python 3.10+
- PostgreSQL 14+
- Redis 7+

### 1. Клонирование репозитория

```bash
cd /home/mohirbek/Projects/Samarqandmall
```

### 2. Создание виртуального окружения

```bash
python3 -m venv venv
source venv/bin/activate  # Для Linux/Mac
# или
venv\Scripts\activate  # Для Windows
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка базы данных PostgreSQL

```bash
# Войдите в PostgreSQL
sudo -u postgres psql

# Создайте базу данных и пользователя
CREATE DATABASE tcmall_db;
CREATE USER tcmall_user WITH PASSWORD 'your_password';
ALTER ROLE tcmall_user SET client_encoding TO 'utf8';
ALTER ROLE tcmall_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE tcmall_user SET timezone TO 'Asia/Tashkent';
GRANT ALL PRIVILEGES ON DATABASE tcmall_db TO tcmall_user;
\q
```

### 5. Настройка переменных окружения

Создайте файл `.env` в корне проекта (скопируйте из `.env.example`):

```bash
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=tcmall_db
DB_USER=tcmall_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

REDIS_URL=redis://127.0.0.1:6379/1
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/0

CINEMA_API_URL=https://api.cinema.uz/movies
```

### 6. Применение миграций

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Создание суперпользователя

```bash
python manage.py createsuperuser
```

### 8. Компиляция сообщений для перевода

```bash
python manage.py makemessages -l en
python manage.py makemessages -l uz
python manage.py compilemessages
```

### 9. Сбор статических файлов

```bash
python manage.py collectstatic --noinput
```

### 10. Запуск сервера разработки

```bash
python manage.py runserver
```

Сайт будет доступен по адресу: http://127.0.0.1:8000/

Админ-панель: http://127.0.0.1:8000/admin/

## 🚀 Запуск Celery (для фоновых задач)

В отдельных терминалах запустите:

```bash
# Celery Worker
celery -A tcmall_project worker -l info

# Celery Beat (планировщик задач)
celery -A tcmall_project beat -l info
```

## 📱 Структура проекта

```
Samarqandmall/
├── apps/
│   ├── tenants/          # Приложение арендаторов
│   │   ├── models.py     # Модели: Category, Tenant, TenantImage, TenantPromotion
│   │   ├── views.py      # Представления для списков и деталей
│   │   ├── admin.py      # Настройки админки
│   │   └── urls.py       # URL-маршруты
│   └── content/          # Приложение контента
│       ├── models.py     # Модели: News, StaticPage, HomeSlider, CinemaMovie
│       ├── views.py      # Представления для главной, новостей и т.д.
│       ├── admin.py      # Настройки админки
│       ├── urls.py       # URL-маршруты
│       └── management/   # Management-команды
│           └── commands/
│               └── fetch_cinema_data.py
├── templates/            # HTML-шаблоны
│   ├── base.html
│   ├── includes/
│   ├── content/
│   └── tenants/
├── static/               # Статические файлы
│   ├── css/
│   ├── js/
│   └── images/
├── media/                # Загружаемые файлы
├── locale/               # Файлы переводов
├── tcmall_project/       # Основная директория проекта
│   ├── settings.py
│   ├── urls.py
│   └── celery.py
├── manage.py
├── requirements.txt
└── README.md
```

## 📚 Основные модели

### Приложение `tenants`

- **Category**: Категории арендаторов
- **Tenant**: Арендаторы (магазины, рестораны и т.д.)
- **TenantImage**: Галерея изображений арендатора
- **TenantPromotion**: Акции и специальные предложения

### Приложение `content`

- **HomeSlider**: Слайдер главной страницы
- **News**: Новости и события
- **NewsCategory**: Категории новостей
- **StaticPage**: Статические страницы
- **CinemaMovie**: Кэш фильмов из API кинотеатра
- **Contact**: Контактная информация

## 🌐 Многоязычность

Проект поддерживает три языка:
- Русский (ru) - основной
- English (en)
- O'zbekcha (uz)

URL автоматически получают префикс языка: `/ru/`, `/en/`, `/uz/`

## 🔧 Доступные management-команды

```bash
# Получить данные о фильмах из API кинотеатра
python manage.py fetch_cinema_data
```

## 📊 Административная панель

Админ-панель включает:
- Управление арендаторами с inline-редактированием галереи и акций
- WYSIWYG-редактор для новостей и статических страниц
- Фильтрация по категориям, этажам, типам
- Предпросмотр изображений и логотипов
- Поддержку переводов через django-modeltranslation

## 🎨 Дизайн-система

Проект следует четко определенной дизайн-системе:

### Цветовая палитра
- Основной фон: `#F9F9F9`
- Текст: `#1A1A1A`
- Акцент (золотой): `#C9A97A`

### Типографика
- Шрифт: Manrope (Google Fonts)
- Заголовок H1: 64px / 36px (desktop/mobile)
- Основной текст: 18px

### Анимации
- Стандартная кривая: `cubic-bezier(0.4, 0, 0.2, 1)`
- Продолжительность: 300ms

## 🔐 Безопасность

Для production-среды:
1. Измените `SECRET_KEY` в `.env`
2. Установите `DEBUG=False`
3. Настройте `ALLOWED_HOSTS`
4. Используйте HTTPS
5. Настройте CORS и CSRF
6. Включите защиту от SQL-инъекций (встроена в Django ORM)

## 📝 TODO

- [ ] Добавить систему бронирования столиков в ресторанах
- [ ] Реализовать программу лояльности
- [ ] Добавить push-уведомления
- [ ] Интеграция с системами оплаты

## 👥 Разработчики

Проект разработан для Samarqand Mall / Samarqand City Mall.

## 📄 Лицензия

Все права защищены © 2025 Samarqand City Mall

---

**Для получения технической поддержки обращайтесь к команде разработки.**

