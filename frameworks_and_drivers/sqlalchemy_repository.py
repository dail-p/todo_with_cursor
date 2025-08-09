"""
SQLAlchemy Repository Implementation

Реализация репозитория с использованием SQLAlchemy.
"""

from typing import List, Optional
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime
from entities.todo import Todo, TodoStatus
from interface_adapters.repositories import TodoRepository

# Создаем базовый класс для моделей
Base = declarative_base()


class TodoModel(Base):
    """SQLAlchemy модель для задач"""
    __tablename__ = "todos"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    status = Column(SQLEnum(TodoStatus), nullable=False, default=TodoStatus.PENDING)
    created_at = Column(DateTime, nullable=False, default=datetime.now)
    updated_at = Column(DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)


class SQLAlchemyTodoRepository(TodoRepository):
    """
    Реализация репозитория задач с использованием SQLAlchemy
    
    Использует SQLite для демонстрации, но легко заменить на PostgreSQL/MySQL
    """
    
    def __init__(self, database_url: str = "sqlite:///./todos.db"):
        self.engine = create_engine(database_url, connect_args={"check_same_thread": False})
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        
        # Создаем таблицы
        Base.metadata.create_all(bind=self.engine)
    
    def _get_db(self) -> Session:
        """Получить сессию базы данных"""
        return self.SessionLocal()
    
    def _model_to_entity(self, model: TodoModel) -> Todo:
        """Преобразовать модель в сущность"""
        return Todo(
            id=model.id,
            title=model.title,
            description=model.description,
            status=model.status,
            created_at=model.created_at,
            updated_at=model.updated_at
        )
    
    def _entity_to_model(self, entity: Todo) -> TodoModel:
        """Преобразовать сущность в модель"""
        return TodoModel(
            id=entity.id,
            title=entity.title,
            description=entity.description,
            status=entity.status,
            created_at=entity.created_at,
            updated_at=entity.updated_at
        )
    
    def create(self, todo: Todo) -> Todo:
        """Создать новую задачу"""
        db = self._get_db()
        try:
            # Убираем ID, чтобы база данных сама его назначила
            model = TodoModel(
                title=todo.title,
                description=todo.description,
                status=todo.status,
                created_at=todo.created_at,
                updated_at=todo.updated_at
            )
            
            db.add(model)
            db.commit()
            db.refresh(model)
            
            return self._model_to_entity(model)
        finally:
            db.close()
    
    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """Получить задачу по ID"""
        db = self._get_db()
        try:
            model = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
            return self._model_to_entity(model) if model else None
        finally:
            db.close()
    
    def get_all(self) -> List[Todo]:
        """Получить все задачи"""
        db = self._get_db()
        try:
            models = db.query(TodoModel).all()
            return [self._model_to_entity(model) for model in models]
        finally:
            db.close()
    
    def update(self, todo: Todo) -> Todo:
        """Обновить задачу"""
        db = self._get_db()
        try:
            model = db.query(TodoModel).filter(TodoModel.id == todo.id).first()
            if not model:
                raise ValueError(f"Задача с ID {todo.id} не найдена")
            
            model.title = todo.title
            model.description = todo.description
            model.status = todo.status
            model.updated_at = datetime.now()
            
            db.commit()
            db.refresh(model)
            
            return self._model_to_entity(model)
        finally:
            db.close()
    
    def delete(self, todo_id: int) -> bool:
        """Удалить задачу по ID"""
        db = self._get_db()
        try:
            model = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
            if not model:
                return False
            
            db.delete(model)
            db.commit()
            return True
        finally:
            db.close()
    
    def get_by_status(self, status: str) -> List[Todo]:
        """Получить задачи по статусу"""
        db = self._get_db()
        try:
            models = db.query(TodoModel).filter(TodoModel.status == status).all()
            return [self._model_to_entity(model) for model in models]
        finally:
            db.close()
