"""
Repository Interfaces

Определяет интерфейсы для работы с данными.
Следует принципу инверсии зависимостей.
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from entities.todo import Todo


class TodoRepository(ABC):
    """
    Интерфейс репозитория для работы с задачами
    
    Определяет контракт для хранения и получения задач.
    Реализация будет в слое Frameworks & Drivers.
    """
    
    @abstractmethod
    def create(self, todo: Todo) -> Todo:
        """Создать новую задачу"""
        pass
    
    @abstractmethod
    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """Получить задачу по ID"""
        pass
    
    @abstractmethod
    def get_all(self) -> List[Todo]:
        """Получить все задачи"""
        pass
    
    @abstractmethod
    def update(self, todo: Todo) -> Todo:
        """Обновить задачу"""
        pass
    
    @abstractmethod
    def delete(self, todo_id: int) -> bool:
        """Удалить задачу по ID"""
        pass
    
    @abstractmethod
    def get_by_status(self, status: str) -> List[Todo]:
        """Получить задачи по статусу"""
        pass
