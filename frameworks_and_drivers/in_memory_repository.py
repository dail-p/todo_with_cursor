"""
In-Memory Repository Implementation

Простая реализация репозитория в памяти для демонстрации.
В реальном проекте здесь была бы база данных.
"""

from typing import List, Optional
from entities.todo import Todo
from interface_adapters.repositories import TodoRepository


class InMemoryTodoRepository(TodoRepository):
    """
    Реализация репозитория задач в памяти
    
    Используется для демонстрации архитектуры.
    В реальном проекте здесь была бы база данных.
    """
    
    def __init__(self):
        self._todos: List[Todo] = []
        self._next_id = 1
    
    def create(self, todo: Todo) -> Todo:
        """Создать новую задачу"""
        todo.id = self._next_id
        self._next_id += 1
        self._todos.append(todo)
        return todo
    
    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """Получить задачу по ID"""
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None
    
    def get_all(self) -> List[Todo]:
        """Получить все задачи"""
        return self._todos.copy()
    
    def update(self, todo: Todo) -> Todo:
        """Обновить задачу"""
        for i, existing_todo in enumerate(self._todos):
            if existing_todo.id == todo.id:
                self._todos[i] = todo
                return todo
        raise ValueError(f"Задача с ID {todo.id} не найдена")
    
    def delete(self, todo_id: int) -> bool:
        """Удалить задачу по ID"""
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                del self._todos[i]
                return True
        return False
    
    def get_by_status(self, status: str) -> List[Todo]:
        """Получить задачи по статусу"""
        return [todo for todo in self._todos if todo.status.value == status]
