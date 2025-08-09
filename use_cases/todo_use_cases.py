"""
Todo Use Cases

Содержит бизнес-логику и сценарии использования для работы с задачами.
Этот слой зависит только от Entities и интерфейсов репозиториев.
"""

from typing import List, Optional
from entities.todo import Todo, TodoStatus
from interface_adapters.repositories import TodoRepository


class CreateTodoUseCase:
    """Сценарий создания новой задачи"""
    
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository
    
    def execute(self, title: str, description: str = "") -> Todo:
        """
        Создать новую задачу
        
        Args:
            title: Заголовок задачи
            description: Описание задачи (опционально)
            
        Returns:
            Созданная задача
            
        Raises:
            ValueError: Если заголовок пустой
        """
        todo = Todo(title=title, description=description)
        return self.todo_repository.create(todo)


class GetTodoUseCase:
    """Сценарий получения задачи по ID"""
    
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository
    
    def execute(self, todo_id: int) -> Optional[Todo]:
        """
        Получить задачу по ID
        
        Args:
            todo_id: ID задачи
            
        Returns:
            Задача или None, если не найдена
        """
        return self.todo_repository.get_by_id(todo_id)


class GetAllTodosUseCase:
    """Сценарий получения всех задач"""
    
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository
    
    def execute(self) -> List[Todo]:
        """
        Получить все задачи
        
        Returns:
            Список всех задач
        """
        return self.todo_repository.get_all()


class UpdateTodoUseCase:
    """Сценарий обновления задачи"""
    
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository
    
    def execute(self, todo_id: int, title: str = None, description: str = None) -> Optional[Todo]:
        """
        Обновить задачу
        
        Args:
            todo_id: ID задачи
            title: Новый заголовок (опционально)
            description: Новое описание (опционально)
            
        Returns:
            Обновленная задача или None, если не найдена
        """
        todo = self.todo_repository.get_by_id(todo_id)
        if not todo:
            return None
        
        if title is not None:
            todo.title = title
        if description is not None:
            todo.description = description
        
        return self.todo_repository.update(todo)


class MarkTodoCompletedUseCase:
    """Сценарий отметки задачи как выполненной"""
    
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository
    
    def execute(self, todo_id: int) -> Optional[Todo]:
        """
        Отметить задачу как выполненную
        
        Args:
            todo_id: ID задачи
            
        Returns:
            Обновленная задача или None, если не найдена
        """
        todo = self.todo_repository.get_by_id(todo_id)
        if not todo:
            return None
        
        todo.mark_as_completed()
        return self.todo_repository.update(todo)


class DeleteTodoUseCase:
    """Сценарий удаления задачи"""
    
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository
    
    def execute(self, todo_id: int) -> bool:
        """
        Удалить задачу
        
        Args:
            todo_id: ID задачи
            
        Returns:
            True, если задача удалена, False если не найдена
        """
        return self.todo_repository.delete(todo_id)


class GetTodosByStatusUseCase:
    """Сценарий получения задач по статусу"""
    
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository
    
    def execute(self, status: str) -> List[Todo]:
        """
        Получить задачи по статусу
        
        Args:
            status: Статус задач
            
        Returns:
            Список задач с указанным статусом
        """
        return self.todo_repository.get_by_status(status)
