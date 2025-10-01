# 🎨 Пиксельно-точное руководство - Samarqand City Mall

## ✅ Реализовано согласно спецификации

### 🔤 Двойная система шрифтов

**Serif (для заголовков):**
- Шрифт: `Cormorant Garamond`
- Начертания: 600, 700
- Использование: все `<h1>`, `<h2>`, `<h3>`, `<h4>`, заголовки новостей

**Sans-serif (для текста):**
- Шрифт: `Manrope`
- Начертания: 400, 500, 700
- Использование: основной текст, навигация, кнопки

### 🎨 Точная цветовая палитра

```css
/* Основные цвета */
--color-bg: #F5F5F5;              /* Очень светлый серый фон */
--color-surface: #FFFFFF;          /* Белый для карточек */
--color-dark: #1D1D1B;            /* Глубокий темно-серый */
--color-text-secondary: #8A8A8A;  /* Вторичный серый текст */

/* Акцентные цвета */
--color-accent-rose: #D6BFAE;     /* Розово-бежевый */
--color-accent-rose-hover: #C8AD9E; /* Темнее при наведении */
```

## 📐 Размеры и пропорции

### Типографика

```css
h1: 72px (desktop) / 42px (mobile) - font-weight: 600
h2: 48px (desktop) / 36px (mobile) - font-weight: 700
h3: 32px - font-weight: 700
h4: 24px - font-weight: 700
p:  18px - font-weight: 400
```

### Скругления

```css
Кнопки: border-radius: 30px (полностью скругленные)
Карточки: border-radius: 20px (выраженное скругление)
```

### Отступы

```css
Секции: padding: 80px 5% (desktop) / 60px 5% (mobile)
Header: padding: 15px 5%
Кнопки: padding: 12px 28px
Карточки: padding: 20px
```

## 🎯 Компоненты

### Кнопки

**Основная кнопка (.btn-primary):**
```css
background: #D6BFAE
color: #1D1D1B
border-radius: 30px
hover: scale(1.05)
```

**Вторичная кнопка (.btn-secondary):**
```css
background: transparent
color: #1D1D1B
border: 1px solid #D6BFAE
hover: background -> #D6BFAE
```

### Карточки категорий

```css
background: #FFFFFF
border-radius: 20px
box-shadow: 0 5px 20px rgba(0, 0, 0, 0.04)
hover: translateY(-10px), box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08)
```

**Изображения в карточках:**
```css
height: 180px
object-fit: contain
margin-bottom: 15px
```

**Заголовки:**
```css
font-family: Manrope (Sans-serif для категорий!)
font-size: 20px
font-weight: 700
```

### Сетки

**Категории (4 колонки):**
```css
grid-template-columns: repeat(4, 1fr)
gap: 25px
```

**Новости (асимметричная):**
```css
grid-template-columns: 1.5fr 1fr 1fr
grid-template-rows: repeat(2, auto)
gap: 25px
```

Большая карточка:
```css
grid-row: span 2
```

### Навигация

**Ссылки:**
```css
color: #1D1D1B
font-weight: 500
font-size: 16px
margin: 0 20px
border-bottom: 2px solid transparent
hover: border-bottom-color -> #D6BFAE
```

## 📄 Структура страниц

### Hero Section

```html
<section class="hero-section">
    <h1>Заголовок 72px</h1>
    <p>Описание 24px</p>
    <button class="btn btn-primary">CTA</button>
</section>
```

### Category Section

```html
<section class="category-section">
    <h2 class="section-title">Заголовок секции</h2>
    <div class="category-grid">
        <div class="category-card">
            <img src="icon.png" alt="">
            <h3 class="category-card__title">Название</h3>
        </div>
    </div>
</section>
```

### News Section

```html
<section class="news-section">
    <h2 class="section-title">Новости</h2>
    <div class="news-grid">
        <article class="news-card large">
            <img src="news.jpg" alt="">
            <div class="news-card-content">
                <time class="news-card-date">01.10.2025</time>
                <h3 class="news-card-title">Заголовок</h3>
                <a href="#" class="news-card-link">Читать далее →</a>
            </div>
        </article>
        <!-- Еще карточки -->
    </div>
</section>
```

## ✨ Анимации

### Transitions

```css
--transition-smooth: all 300ms cubic-bezier(0.4, 0, 0.2, 1)
```

### Hover эффекты

**Кнопки:**
```css
transform: scale(1.05)
```

**Карточки категорий:**
```css
transform: translateY(-10px)
box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08)
```

**Карточки новостей:**
```css
transform: scale(1.03)
```

**Изображения в карточках:**
```css
transform: scale(1.1) (при наведении на карточку)
```

## 📱 Адаптивность

### Breakpoints

```css
Desktop: > 1024px
Tablet: 768px - 1024px
Mobile: < 768px
```

### Mobile изменения

**Сетки:**
```css
Категории: 4 колонки → 1 колонка
Новости: 1.5fr 1fr 1fr → 1 колонка
```

**Типографика:**
```css
h1: 72px → 42px
h2: 48px → 36px
section-title: 48px → 36px
hero p: 24px → 18px
```

**Отступы:**
```css
Секции: 80px 5% → 60px 5%
CTA: 100px 5% → 60px 5%
```

## 🎯 Контрольный чек-лист

### Шрифты
- [x] Cormorant Garamond подключен
- [x] Manrope подключен
- [x] Заголовки используют Serif
- [x] Текст использует Sans-serif
- [x] Названия категорий используют Sans-serif

### Цвета
- [x] Фон: #F5F5F5
- [x] Текст: #1D1D1B
- [x] Акцент: #D6BFAE
- [x] Вторичный текст: #8A8A8A

### Компоненты
- [x] Кнопки скруглены (30px)
- [x] Карточки скруглены (20px)
- [x] Тени соответствуют спецификации
- [x] Hover эффекты реализованы

### Сетки
- [x] Категории: 4 колонки
- [x] Новости: асимметричная сетка
- [x] Большая карточка занимает 2 строки
- [x] Gap: 25px

### Адаптивность
- [x] Mobile breakpoint: 768px
- [x] Tablet breakpoint: 1024px
- [x] Сетки адаптируются
- [x] Шрифты масштабируются

## 📚 Файлы для проверки

1. `static/css/main.css` - переменные и глобальные стили
2. `static/css/components/buttons.css` - кнопки
3. `static/css/components/cards.css` - карточки
4. `static/css/components/header.css` - навигация
5. `static/css/pages/homepage.css` - специфичные стили главной

## 🔧 Как проверить

1. **Откройте** http://127.0.0.1:8000/ru/
2. **Проверьте** инспектором браузера (F12):
   - Шрифты заголовков: `Cormorant Garamond`
   - Шрифты текста: `Manrope`
   - Цвета соответствуют палитре
3. **Протестируйте** hover эффекты на карточках и кнопках
4. **Измените** размер окна для проверки адаптивности

---

**✨ Все стили реализованы согласно пиксельно-точному руководству!**

