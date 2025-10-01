# 📝 Примеры использования Django Admin

## Создание данных через админ-панель

После запуска проекта и входа в админку (`http://127.0.0.1:8000/admin/`), следуйте этим примерам для заполнения контента.

## 1️⃣ Создание категорий арендаторов

### Категория: Одежда и обувь
- **Name (ru)**: Одежда и обувь
- **Name (en)**: Clothing & Footwear
- **Name (uz)**: Kiyim va poyabzal
- **Slug**: clothing-footwear
- **Order**: 1

### Категория: Электроника
- **Name (ru)**: Электроника
- **Name (en)**: Electronics
- **Name (uz)**: Elektronika
- **Slug**: electronics
- **Order**: 2

### Категория: Красота и здоровье
- **Name (ru)**: Красота и здоровье
- **Name (en)**: Beauty & Health
- **Name (uz)**: Go'zallik va salomatlik
- **Slug**: beauty-health
- **Order**: 3

## 2️⃣ Создание арендатора (магазина)

### Пример: Zara
```
Name (ru): Zara
Name (en): Zara
Name (uz): Zara
Slug: zara

Description (ru): Международный бренд одежды и аксессуаров. Предлагаем последние коллекции модной одежды для мужчин, женщин и детей.

Tenant Type: SHOP (Магазин)
Categories: Одежда и обувь
Floor: 2

Phone: +998 71 123 45 67
Website: https://www.zara.com
Working Hours:
{
  "monday": "10:00-22:00",
  "tuesday": "10:00-22:00",
  "wednesday": "10:00-22:00",
  "thursday": "10:00-22:00",
  "friday": "10:00-22:00",
  "saturday": "10:00-22:00",
  "sunday": "10:00-22:00"
}

Map ID: shop-201
Is Active: ✓
Is Featured: ✓
```

### Пример: Apple Store
```
Name: Apple Store
Slug: apple-store
Description (ru): Официальный магазин Apple. iPhone, iPad, MacBook, AirPods и другие продукты Apple.
Tenant Type: SHOP
Categories: Электроника
Floor: 1
Phone: +998 71 234 56 78
Map ID: shop-105
Is Active: ✓
Is Featured: ✓
```

## 3️⃣ Создание ресторана

### Пример: Evos
```
Name: Evos
Slug: evos
Description (ru): Популярная сеть фастфуда. Фирменные бургеры, картофель фри, напитки.
Tenant Type: RESTAURANT
Categories: [создать категорию "Фастфуд"]
Floor: 3
Phone: +998 71 345 67 89
Working Hours:
{
  "monday": "10:00-23:00",
  "tuesday": "10:00-23:00",
  "wednesday": "10:00-23:00",
  "thursday": "10:00-23:00",
  "friday": "10:00-00:00",
  "saturday": "10:00-00:00",
  "sunday": "10:00-23:00"
}
Map ID: restaurant-301
Is Active: ✓
```

## 4️⃣ Создание новости

### Пример: Открытие нового магазина
```
Title (ru): Открытие нового магазина H&M в ТРЦ!
Title (en): H&M store opening at the Mall!
Slug: hm-opening

Category: [создать "Открытия"]

Short Description (ru): Мы рады объявить об открытии нового магазина H&M на 2 этаже торгового центра!

Content (ru):
<p>Дорогие друзья!</p>
<p>Мы рады объявить об открытии нового магазина H&M в нашем торговом центре. Магазин расположен на 2 этаже и занимает площадь более 1000 кв.м.</p>
<p><strong>Специальное предложение при открытии:</strong></p>
<ul>
  <li>Скидка 20% на всю коллекцию в первую неделю</li>
  <li>Подарок при покупке от 500 000 сум</li>
  <li>Розыгрыш призов среди первых 100 покупателей</li>
</ul>
<p>Ждем вас ежедневно с 10:00 до 22:00!</p>

Publish Date: [сегодняшняя дата]
Is Published: ✓
Is Featured: ✓
```

## 5️⃣ Создание слайда главной страницы

### Слайд 1: Летняя распродажа
```
Title (ru): Летняя распродажа! Скидки до 70%
Title (en): Summer Sale! Up to 70% OFF
Subtitle (ru): На одежду, обувь и аксессуары
Button Text (ru): Смотреть магазины
Link: /ru/shops/
Order: 1
Is Active: ✓
```

### Слайд 2: Новый кинотеатр
```
Title (ru): Новый кинотеатр Magic Cinema
Subtitle (ru): Современные залы, 3D и IMAX
Button Text (ru): Расписание сеансов
Link: /ru/entertainment/
Order: 2
Is Active: ✓
```

## 6️⃣ Создание статической страницы

### О нас
```
Title (ru): О торговом центре
Title (en): About the Mall
Slug: about

Content (ru):
<h2>Добро пожаловать в Samarqand City Mall!</h2>
<p>Samarqand City Mall - это современный торгово-развлекательный центр площадью 150 000 кв.м, расположенный в самом центре Ташкента.</p>

<h3>Наши преимущества:</h3>
<ul>
  <li>Более 200 магазинов мировых и локальных брендов</li>
  <li>30+ ресторанов и кафе различных кухонь мира</li>
  <li>Современный кинотеатр с 12 залами</li>
  <li>Развлекательный центр для детей и взрослых</li>
  <li>Бесплатная парковка на 1000+ мест</li>
  <li>Удобное расположение рядом с метро</li>
</ul>

<h3>Часы работы:</h3>
<p>Ежедневно с 10:00 до 22:00</p>

Meta Title: О нас - Samarqand City Mall
Meta Description: Современный торговый центр в центре Ташкента. 200+ магазинов, рестораны, кинотеатр, развлечения.
Is Active: ✓
```

## 7️⃣ Создание акции

### Пример акции для Zara
```
Tenant: Zara
Title (ru): Весенняя коллекция -30%
Description (ru): Скидка 30% на всю весеннюю коллекцию 2024!
Discount Percentage: 30
Start Date: [начало месяца]
End Date: [конец месяца]
Is Active: ✓
```

## 8️⃣ Создание контактов

### Телефон
```
Type: phone
Label (ru): Справочная служба
Value: +998 71 123 45 67
Icon: phone
Order: 1
Is Active: ✓
```

### Email
```
Type: email
Label (ru): Электронная почта
Value: info@tcmall.uz
Icon: envelope
Order: 2
Is Active: ✓
```

### Адрес
```
Type: address
Label (ru): Адрес
Value (ru): г. Ташкент, ул. Амира Темура, 1
Icon: map-marker
Order: 3
Is Active: ✓
```

## 🔄 Тестирование через Django Shell

Вы также можете создавать данные программно:

```python
python manage.py shell
```

```python
from apps.tenants.models import Category, Tenant
from apps.content.models import News, HomeSlider

# Создание категории
category = Category.objects.create(
    name="Одежда и обувь",
    slug="clothing-footwear",
    order=1
)

# Создание магазина
tenant = Tenant.objects.create(
    name="Zara",
    slug="zara",
    description="Международный бренд одежды",
    tenant_type=Tenant.TenantType.SHOP,
    floor=2,
    phone_number="+998 71 123 45 67",
    is_active=True,
    is_featured=True
)
tenant.categories.add(category)

# Создание новости
news = News.objects.create(
    title="Новое открытие",
    slug="new-opening",
    short_description="Открытие нового магазина",
    content="<p>Подробности...</p>",
    is_published=True,
    publish_date="2024-10-01"
)

print("✅ Данные созданы успешно!")
```

## 📊 JSON для рабочих часов

Используйте этот формат для поля `working_hours`:

```json
{
  "monday": "10:00-22:00",
  "tuesday": "10:00-22:00",
  "wednesday": "10:00-22:00",
  "thursday": "10:00-22:00",
  "friday": "10:00-22:00",
  "saturday": "10:00-23:00",
  "sunday": "10:00-21:00"
}
```

Или для круглосуточной работы:
```json
{
  "daily": "24/7"
}
```

## 🎯 Рекомендации по заполнению

1. **Начните с категорий** - создайте 5-10 категорий
2. **Добавьте арендаторов** - минимум 10-15 для тестирования
3. **Загрузите изображения** - логотипы и фото галереи
4. **Создайте новости** - 5-7 новостей с изображениями
5. **Настройте слайдер** - 3-4 слайда на главной
6. **Добавьте акции** - 2-3 активные акции
7. **Заполните контакты** - телефон, email, адрес
8. **Создайте статические страницы** - О нас, Контакты, FAQ

## ✅ Проверка работы

После заполнения данных проверьте:

- ✓ Главная страница отображает слайдер и категории
- ✓ Список магазинов работает с фильтрацией
- ✓ Детальная страница магазина показывает всю информацию
- ✓ Новости отображаются корректно
- ✓ Переключение языков работает
- ✓ Поиск находит нужные объекты
- ✓ Админка удобна для редактирования

---

**Успешного заполнения контента! 📝**

