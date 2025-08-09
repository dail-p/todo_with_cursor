"""
CLI Interface

Командная строка для взаимодействия с приложением.
"""

import sys
from typing import List
from entities.todo import Todo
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


class TodoCLI:
    """Командная строка для управления задачами"""
    
    def __init__(self):
        self.repository = SQLAlchemyTodoRepository()
        self.create_use_case = CreateTodoUseCase(self.repository)
        self.get_use_case = GetTodoUseCase(self.repository)
        self.get_all_use_case = GetAllTodosUseCase(self.repository)
        self.update_use_case = UpdateTodoUseCase(self.repository)
        self.mark_completed_use_case = MarkTodoCompletedUseCase(self.repository)
        self.delete_use_case = DeleteTodoUseCase(self.repository)
        self.get_by_status_use_case = GetTodosByStatusUseCase(self.repository)
    
    def print_help(self):
        """Показать справку"""
        print("""
Доступные команды:
  create <title> [description]  - Создать новую задачу
  list                          - Показать все задачи
  get <id>                      - Показать задачу по ID
  update <id> <title> [desc]    - Обновить задачу
  complete <id>                 - Отметить задачу как выполненную
  delete <id>                   - Удалить задачу
  status <status>               - Показать задачи по статусу
  help                          - Показать эту справку
  exit                          - Выйти из приложения
        """)
    
    def print_todo(self, todo: Todo):
        """Показать задачу"""
        print(f"ID: {todo.id}")
        print(f"Заголовок: {todo.title}")
        print(f"Описание: {todo.description}")
        print(f"Статус: {todo.status.value}")
        print(f"Создано: {todo.created_at}")
        print(f"Обновлено: {todo.updated_at}")
        print("-" * 40)
    
    def print_todos(self, todos: List[Todo]):
        """Показать список задач"""
        if not todos:
            print("Задачи не найдены")
            return
        
        for todo in todos:
            self.print_todo(todo)
    
    def run(self):
        """Запустить CLI"""
        print("Добро пожаловать в Todo CLI!")
        print("Введите 'help' для справки")
        
        while True:
            try:
                command = input("\n> ").strip()
                if not command:
                    continue
                
                parts = command.split()
                cmd = parts[0].lower()
                
                if cmd == "exit":
                    print("До свидания!")
                    break
                elif cmd == "help":
                    self.print_help()
                elif cmd == "create":
                    if len(parts) < 2:
                        print("Ошибка: укажите заголовок задачи")
                        continue
                    
                    title = parts[1]
                    description = " ".join(parts[2:]) if len(parts) > 2 else ""
                    
                    todo = self.create_use_case.execute(title, description)
                    print(f"Создана задача с ID: {todo.id}")
                
                elif cmd == "list":
                    todos = self.get_all_use_case.execute()
                    self.print_todos(todos)
                
                elif cmd == "get":
                    if len(parts) < 2:
                        print("Ошибка: укажите ID задачи")
                        continue
                    
                    try:
                        todo_id = int(parts[1])
                        todo = self.get_use_case.execute(todo_id)
                        if todo:
                            self.print_todo(todo)
                        else:
                            print(f"Задача с ID {todo_id} не найдена")
                    except ValueError:
                        print("Ошибка: ID должен быть числом")
                
                elif cmd == "update":
                    if len(parts) < 3:
                        print("Ошибка: укажите ID и новый заголовок")
                        continue
                    
                    try:
                        todo_id = int(parts[1])
                        title = parts[2]
                        description = " ".join(parts[3:]) if len(parts) > 3 else None
                        
                        todo = self.update_use_case.execute(todo_id, title, description)
                        if todo:
                            print("Задача обновлена")
                            self.print_todo(todo)
                        else:
                            print(f"Задача с ID {todo_id} не найдена")
                    except ValueError:
                        print("Ошибка: ID должен быть числом")
                
                elif cmd == "complete":
                    if len(parts) < 2:
                        print("Ошибка: укажите ID задачи")
                        continue
                    
                    try:
                        todo_id = int(parts[1])
                        todo = self.mark_completed_use_case.execute(todo_id)
                        if todo:
                            print("Задача отмечена как выполненная")
                            self.print_todo(todo)
                        else:
                            print(f"Задача с ID {todo_id} не найдена")
                    except ValueError:
                        print("Ошибка: ID должен быть числом")
                
                elif cmd == "delete":
                    if len(parts) < 2:
                        print("Ошибка: укажите ID задачи")
                        continue
                    
                    try:
                        todo_id = int(parts[1])
                        if self.delete_use_case.execute(todo_id):
                            print(f"Задача с ID {todo_id} удалена")
                        else:
                            print(f"Задача с ID {todo_id} не найдена")
                    except ValueError:
                        print("Ошибка: ID должен быть числом")
                
                elif cmd == "status":
                    if len(parts) < 2:
                        print("Ошибка: укажите статус")
                        continue
                    
                    status = parts[1]
                    todos = self.get_by_status_use_case.execute(status)
                    self.print_todos(todos)
                
                else:
                    print(f"Неизвестная команда: {cmd}")
                    print("Введите 'help' для справки")
            
            except KeyboardInterrupt:
                print("\nДо свидания!")
                break
            except Exception as e:
                print(f"Ошибка: {e}")


def main():
    """Точка входа в приложение"""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
