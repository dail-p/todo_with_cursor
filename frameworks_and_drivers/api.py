"""
HTTP API Interface

Простой HTTP API для взаимодействия с приложением.
Использует FastAPI для демонстрации.
"""

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from entities.todo import Todo, TodoStatus
from use_cases.todo_use_cases import (
    CreateTodoUseCase,
    GetTodoUseCase,
    GetAllTodosUseCase,
    UpdateTodoUseCase,
    MarkTodoCompletedUseCase,
    DeleteTodoUseCase,
    GetTodosByStatusUseCase
)
from frameworks_and_drivers.sqlalchemy_repository import SQLAlchemyTodoRepository


# Pydantic модели для API
class TodoCreate(BaseModel):
    title: str
    description: str = ""

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    created_at: str
    updated_at: str

class TodoAPI:
    """HTTP API для управления задачами"""
    
    def __init__(self):
        self.app = FastAPI(title="Todo API", description="Clean Architecture Todo API")
        self.repository = SQLAlchemyTodoRepository()
        self.setup_routes()
    
    def todo_to_response(self, todo: Todo) -> TodoResponse:
        """Преобразовать задачу в ответ API"""
        return TodoResponse(
            id=todo.id,
            title=todo.title,
            description=todo.description,
            status=todo.status.value,
            created_at=todo.created_at.isoformat() if todo.created_at else "",
            updated_at=todo.updated_at.isoformat() if todo.updated_at else ""
        )
    
    def setup_routes(self):
        """Настроить маршруты API"""
        
        @self.app.post("/todos", response_model=TodoResponse, status_code=201)
        def create_todo(todo_data: TodoCreate):
            """Создать новую задачу"""
            try:
                create_use_case = CreateTodoUseCase(self.repository)
                todo = create_use_case.execute(todo_data.title, todo_data.description)
                return self.todo_to_response(todo)
            except ValueError as e:
                raise HTTPException(status_code=400, detail=str(e))
            except Exception as e:
                raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")
        
        @self.app.get("/todos", response_model=List[TodoResponse])
        def get_all_todos():
            """Получить все задачи"""
            try:
                get_all_use_case = GetAllTodosUseCase(self.repository)
                todos = get_all_use_case.execute()
                return [self.todo_to_response(todo) for todo in todos]
            except Exception as e:
                raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")
        
        @self.app.get("/todos/{todo_id}", response_model=TodoResponse)
        def get_todo(todo_id: int):
            """Получить задачу по ID"""
            try:
                get_use_case = GetTodoUseCase(self.repository)
                todo = get_use_case.execute(todo_id)
                
                if not todo:
                    raise HTTPException(status_code=404, detail="Задача не найдена")
                
                return self.todo_to_response(todo)
            except HTTPException:
                raise
            except Exception as e:
                raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")
        
        @self.app.put("/todos/{todo_id}", response_model=TodoResponse)
        def update_todo(todo_id: int, todo_data: TodoUpdate):
            """Обновить задачу"""
            try:
                update_use_case = UpdateTodoUseCase(self.repository)
                todo = update_use_case.execute(todo_id, todo_data.title, todo_data.description)
                
                if not todo:
                    raise HTTPException(status_code=404, detail="Задача не найдена")
                
                return self.todo_to_response(todo)
            except HTTPException:
                raise
            except Exception as e:
                raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")
        
        @self.app.put("/todos/{todo_id}/complete", response_model=TodoResponse)
        def complete_todo(todo_id: int):
            """Отметить задачу как выполненную"""
            try:
                mark_completed_use_case = MarkTodoCompletedUseCase(self.repository)
                todo = mark_completed_use_case.execute(todo_id)
                
                if not todo:
                    raise HTTPException(status_code=404, detail="Задача не найдена")
                
                return self.todo_to_response(todo)
            except HTTPException:
                raise
            except Exception as e:
                raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")
        
        @self.app.delete("/todos/{todo_id}")
        def delete_todo(todo_id: int):
            """Удалить задачу"""
            try:
                delete_use_case = DeleteTodoUseCase(self.repository)
                success = delete_use_case.execute(todo_id)
                
                if not success:
                    raise HTTPException(status_code=404, detail="Задача не найдена")
                
                return {"message": "Задача удалена"}
            except HTTPException:
                raise
            except Exception as e:
                raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")
        
        @self.app.get("/todos/status/{status}", response_model=List[TodoResponse])
        def get_todos_by_status(status: str):
            """Получить задачи по статусу"""
            try:
                get_by_status_use_case = GetTodosByStatusUseCase(self.repository)
                todos = get_by_status_use_case.execute(status)
                return [self.todo_to_response(todo) for todo in todos]
            except Exception as e:
                raise HTTPException(status_code=500, detail="Внутренняя ошибка сервера")
        
        @self.app.get("/health")
        def health_check():
            """Проверка здоровья API"""
            return {"status": "ok", "message": "Todo API работает"}
    
    def run(self, host='localhost', port=8000):
        """Запустить API сервер"""
        import uvicorn
        uvicorn.run(self.app, host=host, port=port)


def main():
    """Точка входа для API"""
    api = TodoAPI()
    print("Запуск Todo API на http://localhost:8000")
    print("Доступные эндпоинты:")
    print("  POST   /todos                    - Создать задачу")
    print("  GET    /todos                    - Получить все задачи")
    print("  GET    /todos/{id}               - Получить задачу по ID")
    print("  PUT    /todos/{id}               - Обновить задачу")
    print("  PUT    /todos/{id}/complete      - Отметить как выполненную")
    print("  DELETE /todos/{id}               - Удалить задачу")
    print("  GET    /todos/status/{status}    - Получить по статусу")
    print("  GET    /health                   - Проверка здоровья")
    print("  GET    /docs                     - Swagger документация")
    api.run()


if __name__ == "__main__":
    main()
