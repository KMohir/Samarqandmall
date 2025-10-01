#!/bin/bash
# Скрипт для активации виртуального окружения и настройки переменных

# Активируем виртуальное окружение
source venv/bin/activate

# Устанавливаем USE_SQLITE для использования SQLite
export USE_SQLITE=True

echo "✅ Виртуальное окружение активировано!"
echo "✅ USE_SQLITE=True установлено"
echo ""
echo "Теперь вы можете использовать команды Django:"
echo "  - python manage.py createsuperuser"
echo "  - python manage.py runserver"
echo "  - python manage.py migrate"
echo ""

