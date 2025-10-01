# ⚡ Быстрый запуск проекта (БЕЗ PostgreSQL)

## ✅ Проект готов к использованию!

Все зависимости установлены, миграции применены, сервер работает!

### 🚀 Доступ к проекту

- **Сайт**: http://localhost:8000/ru/
- **Админ-панель**: http://localhost:8000/admin/

### 🔑 Создание администратора

**ВАЖНО!** Сначала активируйте виртуальное окружение:

```bash
cd /home/mohirbek/Projects/Samarqandmall

# Способ 1: Использовать готовый скрипт активации
source activate.sh

# Способ 2: Активировать вручную
source venv/bin/activate
export USE_SQLITE=True

# Создать суперпользователя
python manage.py createsuperuser
```

Введите:
- **Username**: admin
- **Email**: admin@tcmall.uz
- **Password**: (ваш пароль)

### 📊 Текущий статус

✅ Виртуальное окружение активировано  
✅ Зависимости установлены (обновлены для Python 3.13)  
✅ Миграции созданы и применены  
✅ Сервер запущен на http://localhost:8000  
✅ Используется SQLite (не требует PostgreSQL)  
✅ Используется локальный кэш (не требует Redis)  

### 🔧 Исправленные проблемы

1. **Pillow 10.3.0 → 10.4.0** (совместимость с Python 3.13)
2. **psycopg2-binary → psycopg3** (поддержка Python 3.13)
3. **django-modeltranslation** обновлен до 0.19.10
4. **TranslationAdmin** временно отключен для упрощения
5. **Добавлена поддержка SQLite** для быстрого старта
6. **Redis заменен на локальный кэш** для разработки (не требует установки)

### 📝 Следующие шаги

#### 1. Создайте суперпользователя (см. выше)

#### 2. Войдите в админ-панель
```
http://localhost:8000/admin/
```

#### 3. Добавьте тестовые данные

Используйте файл `EXAMPLES.md` для примеров заполнения:
- Категории арендаторов
- Магазины и рестораны
- Новости
- Слайдер главной страницы

#### 4. Проверьте основные страницы

- Главная: http://localhost:8000/ru/
- Магазины: http://localhost:8000/ru/shops/
- Рестораны: http://localhost:8000/ru/restaurants/
- Новости: http://localhost:8000/ru/news/
- Схема: http://localhost:8000/ru/scheme/
- Парковка: http://localhost:8000/ru/parking/

### 🔄 Переключение на PostgreSQL

Когда будете готовы использовать PostgreSQL:

1. Установите PostgreSQL:
```bash
sudo apt install postgresql
```

2. Создайте базу данных:
```bash
sudo -u postgres psql
CREATE DATABASE tcmall_db;
CREATE USER tcmall_user WITH PASSWORD 'password123';
GRANT ALL PRIVILEGES ON DATABASE tcmall_db TO tcmall_user;
\q
```

3. Создайте файл `.env` в корне проекта:
```env
USE_SQLITE=False
DB_NAME=tcmall_db
DB_USER=tcmall_user
DB_PASSWORD=password123
DB_HOST=localhost
DB_PORT=5432
```

4. Примените миграции:
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 🌐 Включение многоязычности

Для работы переводов (русский, английский, узбекский):

1. Раскомментируйте `TranslationAdmin` в файлах:
   - `apps/tenants/admin.py`
   - `apps/content/admin.py`

2. Создайте миграции для translated полей:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Создайте файлы переводов:
```bash
python manage.py makemessages -l en
python manage.py makemessages -l uz
python manage.py compilemessages
```

### 📦 Установленные пакеты

| Пакет | Версия | Назначение |
|-------|--------|------------|
| Django | 5.0.6 | Фреймворк |
| psycopg | 3.2.4 | PostgreSQL драйвер |
| django-modeltranslation | 0.19.10 | Многоязычность |
| django-ckeditor | 6.7.1 | WYSIWYG редактор |
| Pillow | 10.4.0 | Обработка изображений |
| requests | 2.32.3 | HTTP клиент |
| redis | 5.0.8 | Кэширование |
| celery | 5.4.0 | Фоновые задачи |
| django-filter | 24.3 | Фильтрация |

### ⚠️ Предупреждения

**CKEditor**: Используется версия 4.22.1, которая устарела. Рекомендуется обновить до CKEditor 5 в будущем.

### 🛠 Полезные команды

```bash
# Запуск сервера (SQLite)
export USE_SQLITE=True
python manage.py runserver

# Создание миграций
python manage.py makemigrations

# Применение миграций
python manage.py migrate

# Создание суперпользователя
python manage.py createsuperuser

# Сбор статических файлов
python manage.py collectstatic

# Django shell
python manage.py shell

# Получение данных из API кинотеатра
python manage.py fetch_cinema_data
```

### 📚 Документация

- **README.md** - Полное описание проекта
- **QUICKSTART.md** - Быстрый старт
- **setup_instructions.md** - Детальные инструкции
- **EXAMPLES.md** - Примеры заполнения данных

### 🎯 Готово!

Проект полностью настроен и готов к разработке!

Начните с заполнения контента через админ-панель: http://localhost:8000/admin/

---

**Успешной разработки! 🚀**

