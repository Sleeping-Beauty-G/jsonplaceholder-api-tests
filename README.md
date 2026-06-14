# API Tests for JSONPlaceholder

## Описание проекта

Проект содержит автоматизированные тесты для проверки базовых операций REST API (GET, POST, PUT, DELETE) эндпоинта `/posts` публичного API JSONPlaceholder.

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest tests/ -v
```

## Структура проекта

```
project/
│
├── tests/
│   ├── __init__.py
│   ├── test_posts.py
│   └── conftest.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Проверяемые сценарии

* Получение списка постов;
* Получение отдельного поста;
* Проверка несуществующего ресурса;
* Создание нового поста;
* Обновление существующего поста;
* Удаление поста.

## Пример вывода

```
9 passed in 3.91s
```
