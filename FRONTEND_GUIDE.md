# 🎨 Frontend Guide - Samarqand City Mall

## 📁 Структура CSS файлов

```
static/
├── css/
│   ├── main.css                 # Глобальные стили, переменные, типографика
│   ├── components/              # Компоненты
│   │   ├── header.css          # Стили шапки сайта
│   │   ├── footer.css          # Стили подвала
│   │   ├── cards.css           # Карточки (категории, новости, арендаторы)
│   │   └── buttons.css         # Кнопки
│   └── pages/                   # Стили для конкретных страниц
└── js/
    └── main.js                  # Основной JavaScript
```

## 🎨 CSS Переменные

Все основные цвета и параметры определены в `:root` в `main.css`:

```css
--color-bg: #F9F9F9;              /* Фон страницы */
--color-surface: #FFFFFF;          /* Фон карточек */
--color-text-primary: #1A1A1A;    /* Основной текст */
--color-text-secondary: #6B6B6B;  /* Вторичный текст */
--color-accent: #C9A97A;          /* Акцентный цвет (золотой) */
--color-accent-hover: #B89869;    /* Акцент при наведении */
--color-border: #EAEAEA;          /* Цвет границ */
```

## 🔤 Классы типографики

```html
<h1>Заголовок H1</h1>              <!-- 64px / 36px (desktop/mobile) -->
<h2>Заголовок H2</h2>              <!-- 48px / 28px -->
<h3>Заголовок H3</h3>              <!-- 32px / 24px -->
<h4>Заголовок H4</h4>              <!-- 24px / 20px -->
<p>Основной текст параграфа</p>    <!-- 18px / 16px -->
```

## 🎯 Классы кнопок

### Базовое использование:

```html
<!-- Основная кнопка -->
<button class="btn btn--primary">Основная кнопка</button>

<!-- Вторичная кнопка -->
<button class="btn btn--secondary">Вторичная кнопка</button>

<!-- Большая кнопка -->
<button class="btn btn--primary btn--large">Большая кнопка</button>

<!-- Маленькая кнопка -->
<button class="btn btn--secondary btn--small">Маленькая</button>

<!-- Кнопка на всю ширину -->
<button class="btn btn--primary btn--block">Полная ширина</button>

<!-- Отключенная кнопка -->
<button class="btn btn--primary" disabled>Отключена</button>
```

### Кнопка с иконкой:

```html
<button class="btn btn--primary btn-icon">
    <svg><!-- иконка --></svg>
    <span>С иконкой</span>
</button>
```

## 📦 Карточки

### Карточка категории:

```html
<div class="category-grid">
    <a href="#" class="category-card">
        <div class="category-card__icon">
            <svg><!-- иконка --></svg>
        </div>
        <h3 class="category-card__title">Название категории</h3>
    </a>
</div>
```

### Карточка арендатора:

```html
<div class="tenants-grid">
    <div class="tenant-card">
        <div class="tenant-card__logo">
            <img src="logo.jpg" alt="Logo">
        </div>
        <div class="tenant-card__content">
            <h3 class="tenant-card__name">Название</h3>
            <div class="tenant-card__meta">
                <span class="tenant-card__floor">Этаж 2</span>
            </div>
        </div>
    </div>
</div>
```

### Карточка новости:

```html
<div class="news-grid">
    <article class="news-card">
        <div class="news-card__image">
            <img src="news.jpg" alt="News">
        </div>
        <div class="news-card__content">
            <time class="news-card__date">01.10.2025</time>
            <h3 class="news-card__title">Заголовок новости</h3>
            <p class="news-card__excerpt">Краткое описание...</p>
            <span class="news-card__category">Категория</span>
        </div>
    </article>
</div>
```

## ✨ Анимации

### Анимация появления при прокрутке:

Добавьте класс `reveal` к любому элементу:

```html
<section class="category-grid reveal">
    <!-- Контент -->
</section>
```

JavaScript автоматически применит анимацию появления при прокрутке.

### Плавное появление:

```html
<div class="fade-in">
    <!-- Контент появится с анимацией -->
</div>
```

## 📱 Адаптивность

Все компоненты адаптивны и работают на мобильных устройствах:

- **Desktop**: > 1024px - полная версия
- **Tablet**: 768px - 1024px - адаптированная навигация
- **Mobile**: < 768px - мобильное меню

## 🔧 JavaScript функции

### Основные функции из `main.js`:

```javascript
// Sticky header - автоматически работает
// Mobile menu - автоматически работает
// Search overlay - автоматически работает
// Scroll reveal - автоматически работает
// Smooth scroll - автоматически работает
```

### Утилиты:

```javascript
// Debounce
const debouncedFunction = debounce(() => {
    // ваш код
}, 300);

// Throttle
const throttledFunction = throttle(() => {
    // ваш код
}, 300);

// Проверка видимости
if (isElementInViewport(element)) {
    // элемент виден
}
```

## 🎯 Как использовать в шаблонах

### 1. Подключение стилей (уже в base.html):

```django
{% load static %}

<link rel="stylesheet" href="{% static 'css/main.css' %}">
<link rel="stylesheet" href="{% static 'css/components/header.css' %}">
<link rel="stylesheet" href="{% static 'css/components/footer.css' %}">
<link rel="stylesheet" href="{% static 'css/components/cards.css' %}">
<link rel="stylesheet" href="{% static 'css/components/buttons.css' %}">
```

### 2. Использование анимаций:

```django
<section class="category-grid reveal">
    {% for category in categories %}
        <a href="#" class="category-card">
            <!-- контент -->
        </a>
    {% endfor %}
</section>
```

### 3. Использование кнопок:

```django
<a href="{% url 'content:news_list' %}" class="btn btn--primary">
    Все новости
</a>
```

## 📊 Layout структура

### Контейнер:

```html
<div class="container">
    <!-- max-width: 1200px, центрирован -->
</div>
```

### Секция:

```html
<section class="section">
    <!-- padding: 80px 0 -->
</section>

<section class="section section--dark">
    <!-- темный фон -->
</section>
```

### Заголовок секции:

```html
<section class="section">
    <div class="container">
        <h2 class="section__title">Заголовок секции</h2>
        <!-- контент -->
    </div>
</section>
```

## 🎨 Кастомизация

### Изменение цветов:

Отредактируйте переменные в `static/css/main.css`:

```css
:root {
    --color-accent: #ВАШ_ЦВЕТ;
    --color-accent-hover: #ВАШ_ЦВЕТ_ТЕМНЕЕ;
}
```

### Добавление новых компонентов:

1. Создайте файл в `static/css/components/`
2. Подключите в `base.html`
3. Используйте CSS переменные для совместимости

## ⚡ Производительность

### Оптимизация изображений:

```html
<!-- Ленивая загрузка -->
<img data-src="image.jpg" alt="Description">
```

JavaScript автоматически загрузит изображение при прокрутке.

### Минификация:

Для production минифицируйте CSS и JS:

```bash
# Пример с npm
npm install -g csso-cli
csso static/css/main.css -o static/css/main.min.css
```

## 🐛 Troubleshooting

### Стили не применяются:

1. Проверьте подключение в `base.html`
2. Убедитесь, что `collectstatic` выполнен
3. Очистите кэш браузера (Ctrl+Shift+R)

### Анимации не работают:

1. Проверьте наличие класса `reveal`
2. Убедитесь, что `main.js` подключен
3. Проверьте консоль браузера на ошибки

### Мобильное меню не открывается:

1. Проверьте наличие элементов с классами `.site-header__burger` и `.mobile-menu`
2. Убедитесь, что JavaScript загружен

## 📚 Дополнительные ресурсы

- [CSS Grid Guide](https://css-tricks.com/snippets/css/complete-guide-grid/)
- [Flexbox Guide](https://css-tricks.com/snippets/css/a-guide-to-flexbox/)
- [Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)

---

**Создано для проекта Samarqand City Mall** 🏢

