# Design Document

## Overview

Веб-приложение на Python Flask, посвящённое образу Евгения Онегина. Сайт представляет собой многостраничное приложение с интерактивными элементами, включая мини-игру викторину. Дизайн выполнен в стилистике XIX века с использованием современных веб-технологий.

## Architecture

### Технологический стек

- **Backend**: Python 3.11+, Flask 3.x
- **Frontend**: HTML5, CSS3, JavaScript (vanilla)
- **Шаблонизатор**: Jinja2
- **Стили**: Custom CSS с CSS Variables для темизации
- **Данные**: JSON-файлы для хранения контента и вопросов викторины

### Структура проекта

```
evgeny-onegin-website/
├── app.py                    # Главный файл Flask приложения
├── static/
│   ├── css/
│   │   └── style.css         # Основные стили
│   ├── js/
│   │   └── quiz.js           # Логика мини-игры
│   └── images/               # Изображения и иллюстрации
├── templates/
│   ├── base.html             # Базовый шаблон
│   ├── index.html            # Главная страница
│   ├── profile.html          # Внутренний мир персонажа
│   ├── relations.html        # Взаимоотношения
│   ├── plot.html             # Сюжетные линии
│   └── game.html             # Мини-игра
├── data/
│   ├── profile.json          # Данные о персонаже
│   ├── relations.json        # Данные о взаимоотношениях
│   ├── plot.json             # Сюжетные линии
│   └── quiz.json             # Вопросы викторины
└── requirements.txt          # Зависимости Python
```

### Диаграмма архитектуры

```mermaid
graph TB
    subgraph Client["Браузер пользователя"]
        HTML[HTML Pages]
        CSS[CSS Styles]
        JS[JavaScript]
    end
    
    subgraph Server["Flask Server"]
        App[app.py]
        Routes[Routes]
        Templates[Jinja2 Templates]
    end
    
    subgraph Data["Data Layer"]
        ProfileData[profile.json]
        RelationsData[relations.json]
        PlotData[plot.json]
        QuizData[quiz.json]
    end
    
    Client --> Server
    Routes --> Templates
    App --> Routes
    Routes --> Data
```

## Components and Interfaces

### Flask Routes

| Route | Method | Description | Template |
|-------|--------|-------------|----------|
| `/` | GET | Главная страница | index.html |
| `/profile` | GET | Внутренний мир Онегина | profile.html |
| `/relations` | GET | Взаимоотношения с персонажами | relations.html |
| `/relations/<character>` | GET | Детали отношений с конкретным персонажем | relations.html |
| `/plot` | GET | Сюжетные линии | plot.html |
| `/game` | GET | Страница мини-игры | game.html |
| `/api/quiz` | GET | API для получения вопросов викторины | JSON response |

### Компоненты страниц

#### 1. Базовый шаблон (base.html)
- Навигационное меню (фиксированное)
- Футер с информацией об авторе
- Подключение стилей и скриптов
- Meta-теги для SEO

#### 2. Главная страница (index.html)
- Hero-секция с портретом Онегина
- Эпиграф из романа
- Карточки-превью разделов
- Анимированные переходы

#### 3. Профиль персонажа (profile.html)
- Секция "Внешность" с описанием и иллюстрацией
- Секция "Психологический портрет"
- Секция "Эволюция характера"
- Боковая панель с цитатами критиков
- Аккордеон для развёрнутых цитат из текста

#### 4. Взаимоотношения (relations.html)
- Интерактивная схема связей (SVG)
- Карточки персонажей: Татьяна, Ленский, Ольга
- Модальные окна с детальным анализом
- Ключевые цитаты для каждых отношений

#### 5. Сюжетные линии (plot.html)
- Вертикальный таймлайн событий
- Карточки событий с иллюстрациями
- Цитаты из соответствующих глав
- Причинно-следственные связи

#### 6. Мини-игра (game.html)
- Стартовый экран с правилами
- Интерфейс вопроса с вариантами ответов
- Прогресс-бар
- Экран результатов с интерпретацией

## Data Models

### profile.json
```json
{
  "appearance": {
    "description": "Описание внешности из текста",
    "quotes": [
      {
        "text": "Цитата",
        "chapter": 1,
        "stanza": 4
      }
    ]
  },
  "psychology": {
    "traits": ["хандра", "скука", "разочарование"],
    "analysis": "Анализ внутреннего мира",
    "critics": {
      "lotman": "Мнение Лотмана",
      "belinsky": "Мнение Белинского",
      "arkhangelsky": "Мнение Архангельского"
    }
  },
  "evolution": [
    {
      "stage": "Начало романа",
      "description": "Описание",
      "chapter_range": "1-2"
    }
  ]
}
```

### relations.json
```json
{
  "tatiana": {
    "name": "Татьяна Ларина",
    "relationship_type": "Любовная линия",
    "description": "Описание отношений",
    "key_scenes": [
      {
        "title": "Письмо Татьяны",
        "chapter": 3,
        "description": "Описание сцены",
        "quote": "Цитата"
      }
    ],
    "analysis": "Литературоведческий анализ"
  },
  "lensky": { ... },
  "olga": { ... }
}
```

### plot.json
```json
{
  "events": [
    {
      "id": 1,
      "title": "Приезд в деревню",
      "chapter": 1,
      "date": "Лето",
      "description": "Описание события",
      "quote": "Цитата из текста",
      "consequences": ["id событий-последствий"],
      "image": "village.jpg"
    }
  ]
}
```

### quiz.json
```json
{
  "questions": [
    {
      "id": 1,
      "difficulty": "easy",
      "question": "Текст вопроса",
      "options": ["A", "B", "C", "D"],
      "correct": 0,
      "explanation": "Объяснение правильного ответа",
      "source": "Глава 1, строфа 5"
    }
  ]
}
```

## Error Handling

### HTTP Errors
- **404**: Кастомная страница "Страница не найдена" в стиле сайта
- **500**: Страница ошибки сервера с предложением вернуться на главную

### Валидация данных
- Проверка существования JSON-файлов при запуске
- Fallback-значения для отсутствующих полей
- Логирование ошибок чтения данных

### JavaScript Errors
- Try-catch для API-запросов в викторине
- Graceful degradation при отключённом JavaScript
- Сообщения об ошибках для пользователя

## Testing Strategy

### Unit Tests
- Тестирование Flask routes (status codes, templates)
- Тестирование загрузки JSON-данных
- Тестирование API endpoint для викторины

### Integration Tests
- Проверка рендеринга шаблонов с данными
- Проверка навигации между страницами

### Manual Testing
- Визуальная проверка на разных устройствах
- Проверка работы викторины
- Проверка всех ссылок и переходов

## Visual Design

### Цветовая палитра
```css
:root {
  --primary: #8B4513;      /* Коричневый - основной */
  --secondary: #D4AF37;    /* Золотой - акцент */
  --background: #FDF5E6;   /* Старая бумага */
  --text: #2C1810;         /* Тёмно-коричневый */
  --accent: #800020;       /* Бордовый - выделение */
  --light: #FAF0E6;        /* Светлый фон */
}
```

### Типографика
- Заголовки: Georgia, serif (классический стиль)
- Основной текст: 'PT Serif', serif (читаемость)
- Цитаты: курсив, увеличенный размер
- Размеры: 16px base, масштабирование 1.25

### Адаптивность
- Desktop: > 1024px (полная версия)
- Tablet: 768px - 1024px (адаптированная навигация)
- Mobile: < 768px (мобильное меню, вертикальная раскладка)

### Визуальные элементы
- Декоративные рамки в стиле XIX века
- Виньетки и орнаменты
- Иллюстрации в стиле гравюр
- Плавные анимации переходов
