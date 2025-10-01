# 🚀 Быстрый старт - Samarqand City Mall

## Что создано

✅ **Полный Django проект** с архитектурой согласно ТЗ
✅ **2 приложения**: `tenants` (арендаторы) и `content` (контент)
✅ **11 моделей данных** с поддержкой 3 языков
✅ **Кастомизированная админ-панель** Django
✅ **Class-Based Views** для всех страниц
✅ **HTML шаблоны** с современным дизайном
✅ **CSS и JavaScript** файлы
✅ **Celery интеграция** для фоновых задач
✅ **Полная документация**

## 📁 Структура проекта

```
Samarqandmall/
├── apps/
│   ├── tenants/          # Магазины, рестораны, развлечения
│   │   ├── models.py     # Category, Tenant, TenantImage, TenantPromotion
│   │   ├── views.py      # ListView, DetailView
│   │   ├── admin.py      # Кастомная админка
│   │   ├── urls.py       
│   │   └── translation.py
│   └── content/          # Новости, страницы, слайдер
│       ├── models.py     # News, StaticPage, HomeSlider, CinemaMovie
│       ├── views.py      
│       ├── admin.py      
│       ├── urls.py       
│       ├── tasks.py      # Celery задачи
│       └── management/commands/fetch_cinema_data.py
├── templates/
│   ├── base.html
│   ├── includes/
│   │   ├── header.html
│   │   └── footer.html
│   ├── content/
│   │   ├── home.html
│   │   ├── news_list.html
│   │   ├── news_detail.html
│   │   ├── scheme.html
│   │   ├── parking.html
│   │   └── how2get.html
│   └── tenants/
│       ├── tenant_list.html
│       └── tenant_detail.html
├── static/
│   ├── css/main.css
│   └── js/main.js
├── tcmall_project/
│   ├── settings.py       # Настройки с PostgreSQL, Redis, i18n
│   ├── urls.py           # URL routing с i18n_patterns
│   ├── celery.py         # Конфигурация Celery
│   └── wsgi.py
├── requirements.txt
├── manage.py
├── README.md             # Полная документация
└── setup_instructions.md # Детальные инструкции
```

## ⚡ Запуск за 5 минут

### 1️⃣ Установка зависимостей

```bash
cd /home/mohirbek/Projects/Samarqandmall
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2️⃣ Настройка PostgreSQL

```bash
sudo -u postgres psql
```

В PostgreSQL:
```sql
CREATE DATABASE tcmall_db;
CREATE USER tcmall_user WITH PASSWORD 'password123';
GRANT ALL PRIVILEGES ON DATABASE tcmall_db TO tcmall_user;
\q
```

### 3️⃣ Создание .env файла

Создайте файл `.env` в корне проекта:
```bash
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=tcmall_db
DB_USER=tcmall_user
DB_PASSWORD=password123
DB_HOST=localhost
DB_PORT=5432

REDIS_URL=redis://127.0.0.1:6379/1
```

### 4️⃣ Миграции и суперпользователь

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 5️⃣ Запуск сервера

```bash
python manage.py runserver
```

🎉 Готово! Откройте: **http://127.0.0.1:8000/**

## 📊 Основные URL

| Страница | URL |
|----------|-----|
| Главная | `/ru/` |
| Админ-панель | `/admin/` |
| Магазины | `/ru/shops/` |
| Рестораны | `/ru/restaurants/` |
| Развлечения | `/ru/entertainment/` |
| Услуги | `/ru/services/` |
| Новости | `/ru/news/` |
| Схема ТРЦ | `/ru/scheme/` |
| Парковка | `/ru/parking/` |
| Как добраться | `/ru/how2get/` |

## 🌐 Языки

Проект поддерживает 3 языка:
- 🇷🇺 Русский (по умолчанию) - `/ru/`
- 🇬🇧 English - `/en/`
- 🇺🇿 O'zbekcha - `/uz/`

## 🎨 Модели данных

### Приложение `tenants`
- ✅ **Category** - Категории (Одежда, Электроника и т.д.)
- ✅ **Tenant** - Арендаторы с полями: название, описание, логотип, этаж, контакты
- ✅ **TenantImage** - Галерея изображений
- ✅ **TenantPromotion** - Акции и скидки

### Приложение `content`
- ✅ **HomeSlider** - Слайдер главной страницы
- ✅ **News** + **NewsCategory** - Система новостей
- ✅ **StaticPage** - Статические страницы
- ✅ **CinemaMovie** - Фильмы из API кинотеатра
- ✅ **Contact** - Контакты ТРЦ

## 🔧 Дополнительные возможности

### Celery (фоновые задачи)
```bash
# Terminal 1
celery -A tcmall_project worker -l info

# Terminal 2
celery -A tcmall_project beat -l info
```

### Получение данных из API кинотеатра
```bash
python manage.py fetch_cinema_data
```

### Компиляция переводов
```bash
python manage.py makemessages -l en -l uz
python manage.py compilemessages
```

## 📝 Что дальше?

1. **Заполнить контент через админ-панель** (`/admin/`)
   - Добавить категории
   - Создать арендаторов (магазины, рестораны)
   - Загрузить новости
   - Настроить слайдер главной страницы

2. **Добавить SVG карту** для интерактивной схемы ТРЦ
   - Создать SVG файл с полигонами
   - Привязать `map_id` к арендаторам

3. **Настроить интеграцию с API кинотеатра**
   - Указать реальный URL API в `.env`
   - Настроить Celery Beat для автоматической загрузки

4. **Кастомизировать дизайн**
   - Отредактировать `static/css/main.css`
   - Добавить логотип и фирменные цвета

5. **Production развертывание**
   - Настроить Nginx + Gunicorn
   - Получить SSL сертификат
   - Настроить резервное копирование БД

## 📚 Документация

- **README.md** - Полное описание проекта
- **setup_instructions.md** - Детальные инструкции по установке
- **Django Docs** - https://docs.djangoproject.com/

## 🆘 Поддержка

При возникновении проблем:
1. Проверьте `setup_instructions.md` - раздел "Устранение проблем"
2. Убедитесь, что PostgreSQL и Redis запущены
3. Проверьте настройки в `.env` файле

## 🎯 Ключевые особенности

✨ **Многоязычность** - django-modeltranslation  
✨ **Админ-панель** - WYSIWYG редактор, inline editing  
✨ **Фильтрация** - по категориям, этажам, типам  
✨ **SEO-friendly** - meta теги, sitemap  
✨ **Производительность** - Redis кэширование  
✨ **Масштабируемость** - Celery для фоновых задач  

---

**Успешного запуска! 🚀**

_Разработано для Samarqand City Mall / Samarqand Mall_

