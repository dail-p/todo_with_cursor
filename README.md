# Clean Architecture Todo Application

Проект демонстрирует принципы Чистой архитектуры Роберта Мартина на примере простого CRUD-приложения для управления списком задач.

## Архитектура

Проект разделен на слои согласно принципам Clean Architecture:

### 1. Entities (Сущности)
- **entities/todo.py** - Бизнес-объект Todo с бизнес-правилами
- Содержит валидацию и бизнес-логику
- Не зависит от других слоев

### 2. Use Cases (Сценарии использования)
- **use_cases/todo_use_cases.py** - Бизнес-логика и сценарии использования
- Зависит только от Entities и интерфейсов репозиториев
- Содержит все операции CRUD для задач

### 3. Interface Adapters (Адаптеры интерфейсов)
- **interface_adapters/repositories.py** - Интерфейсы репозиториев
- Определяет контракты для работы с данными
- Следует принципу инверсии зависимостей

### 4. Frameworks & Drivers (Фреймворки и драйверы)
- **frameworks_and_drivers/sqlalchemy_repository.py** - Реализация репозитория с SQLAlchemy
- **frameworks_and_drivers/in_memory_repository.py** - Реализация репозитория в памяти
- **frameworks_and_drivers/cli.py** - Командная строка
- **frameworks_and_drivers/api.py** - HTTP API (FastAPI)

## Установка и запуск

### Требования
- Python 3.11+

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Запуск CLI
```bash
python3 run_cli.py
```

### Запуск API
```bash
python3 run_api.py
```

### Демонстрация
```bash
python3 demo.py
```

## Использование

### CLI Команды
```
create <title> [description]  - Создать новую задачу
list                          - Показать все задачи
get <id>                      - Показать задачу по ID
update <id> <title> [desc]    - Обновить задачу
complete <id>                 - Отметить задачу как выполненную
delete <id>                   - Удалить задачу
status <status>               - Показать задачи по статусу
help                          - Показать справку
exit                          - Выйти из приложения
```

### API Эндпоинты
```
POST   /todos                    - Создать задачу
GET    /todos                    - Получить все задачи
GET    /todos/{id}               - Получить задачу по ID
PUT    /todos/{id}               - Обновить задачу
PUT    /todos/{id}/complete      - Отметить как выполненную
DELETE /todos/{id}               - Удалить задачу
GET    /todos/status/{status}    - Получить по статусу
GET    /health                   - Проверка здоровья
GET    /docs                     - Swagger документация
```

## Тестирование

### Запуск всех тестов
```bash
python -m unittest discover tests
```

### Запуск тестов по слоям
```bash
python3 -m unittest tests.test_entities
python3 -m unittest tests.test_use_cases
python3 -m unittest tests.test_repository
python3 -m unittest tests.test_sqlalchemy_repository
```

## Принципы SOLID

1. **Single Responsibility Principle (SRP)** - Каждый класс имеет одну ответственность
2. **Open/Closed Principle (OCP)** - Код открыт для расширения, закрыт для изменения
3. **Liskov Substitution Principle (LSP)** - Подтипы могут заменять базовые типы
4. **Interface Segregation Principle (ISP)** - Интерфейсы разделены на специфичные
5. **Dependency Inversion Principle (DIP)** - Зависимости от абстракций, а не от конкреций

## Преимущества архитектуры

1. **Тестируемость** - Легко писать unit-тесты благодаря разделению слоев
2. **Независимость от фреймворков** - Бизнес-логика не зависит от внешних библиотек
3. **Независимость от UI** - Можно легко заменить CLI на веб-интерфейс
4. **Независимость от базы данных** - Можно заменить in-memory на PostgreSQL
5. **Независимость от внешних агентов** - Бизнес-правила не зависят от внешних сервисов

## Структура проекта

```
clean_architecture_todo/
├── entities/
│   ├── __init__.py
│   └── todo.py
├── use_cases/
│   ├── __init__.py
│   └── todo_use_cases.py
├── interface_adapters/
│   ├── __init__.py
│   └── repositories.py
├── frameworks_and_drivers/
│   ├── __init__.py
│   ├── in_memory_repository.py
│   ├── sqlalchemy_repository.py
│   ├── cli.py
│   └── api.py
├── tests/
│   ├── __init__.py
│   ├── test_entities.py
│   ├── test_use_cases.py
│   ├── test_repository.py
│   └── test_sqlalchemy_repository.py
├── __init__.py
├── demo.py
├── run_api.py
├── run_cli.py
├── requirements.txt
└── README.md
```
