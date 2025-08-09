"""
Todo Entity

Бизнес-объект для представления задачи.
Содержит бизнес-правила и валидацию.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from enum import Enum


class TodoStatus(Enum):
    """Статусы задачи"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


@dataclass
class Todo:
    """
    Сущность задачи
    
    Содержит бизнес-правила:
    - Заголовок не может быть пустым
    - Описание может быть пустым
    - Статус должен быть валидным
    - Дата создания устанавливается автоматически
    """
    
    id: Optional[int] = None
    title: str = ""
    description: str = ""
    status: TodoStatus = TodoStatus.PENDING
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Валидация и установка значений по умолчанию"""
        if not self.title.strip():
            raise ValueError("Заголовок задачи не может быть пустым")
        
        if self.created_at is None:
            self.created_at = datetime.now()
        
        if self.updated_at is None:
            self.updated_at = datetime.now()
    
    def mark_as_completed(self) -> None:
        """Отметить задачу как выполненную"""
        self.status = TodoStatus.COMPLETED
        self.updated_at = datetime.now()
    
    def mark_as_in_progress(self) -> None:
        """Отметить задачу как выполняемую"""
        self.status = TodoStatus.IN_PROGRESS
        self.updated_at = datetime.now()
    
    def cancel(self) -> None:
        """Отменить задачу"""
        self.status = TodoStatus.CANCELLED
        self.updated_at = datetime.now()
    
    def is_completed(self) -> bool:
        """Проверить, выполнена ли задача"""
        return self.status == TodoStatus.COMPLETED
    
    def is_cancelled(self) -> bool:
        """Проверить, отменена ли задача"""
        return self.status == TodoStatus.CANCELLED
    
    def __str__(self) -> str:
        return f"Todo(id={self.id}, title='{self.title}', status={self.status.value})"
