#!/usr/bin/env python3
"""
Demo Script

Демонстрация работы Clean Architecture Todo Application
"""

import sys
import os

# Добавляем текущую директорию в путь
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from entities.todo import Todo, TodoStatus
from use_cases.todo_use_cases import (
    CreateTodoUseCase,
    GetAllTodosUseCase,
    MarkTodoCompletedUseCase
)
from frameworks_and_drivers.sqlalchemy_repository import SQLAlchemyTodoRepository


def demo_clean_architecture():
    """Демонстрация работы Clean Architecture"""
    
    print("=" * 60)
    print("ДЕМОНСТРАЦИЯ CLEAN ARCHITECTURE TODO APPLICATION")
    print("=" * 60)
    
    # Создаем репозиторий (Frameworks & Drivers)
    repository = SQLAlchemyTodoRepository()
    
    # Создаем use cases (Use Cases)
    create_use_case = CreateTodoUseCase(repository)
    get_all_use_case = GetAllTodosUseCase(repository)
    mark_completed_use_case = MarkTodoCompletedUseCase(repository)
    
    print("\n1. Создание задач...")
    
    # Создаем несколько задач
    todo1 = create_use_case.execute("Изучить Clean Architecture", "Прочитать книгу Роберта Мартина")
    print(f"   Создана задача: {todo1}")
    
    todo2 = create_use_case.execute("Написать тесты", "Покрыть код unit-тестами")
    print(f"   Создана задача: {todo2}")
    
    todo3 = create_use_case.execute("Рефакторинг кода", "Улучшить структуру проекта")
    print(f"   Создана задача: {todo3}")
    
    print("\n2. Получение всех задач...")
    todos = get_all_use_case.execute()
    for todo in todos:
        print(f"   {todo}")
    
    print("\n3. Отметка задачи как выполненной...")
    completed_todo = mark_completed_use_case.execute(todo1.id)
    print(f"   Задача отмечена как выполненная: {completed_todo}")
    
    print("\n4. Финальный список задач...")
    todos = get_all_use_case.execute()
    for todo in todos:
        status_icon = "✅" if todo.is_completed() else "⏳"
        print(f"   {status_icon} {todo}")
    
    print("\n" + "=" * 60)
    print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
    print("=" * 60)
    
    print("\nПреимущества Clean Architecture:")
    print("✅ Бизнес-логика независима от фреймворков")
    print("✅ Легко тестировать каждый слой отдельно")
    print("✅ Можно заменить любой слой без влияния на другие")
    print("✅ Четкое разделение ответственности")
    print("✅ Следование принципам SOLID")


if __name__ == "__main__":
    demo_clean_architecture()
