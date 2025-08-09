"""
Tests for Repository Implementation

Тесты для реализации репозитория в памяти.
"""

import unittest
from entities.todo import Todo, TodoStatus
from frameworks_and_drivers.in_memory_repository import InMemoryTodoRepository


class TestInMemoryTodoRepository(unittest.TestCase):
    """Тесты для репозитория в памяти"""
    
    def setUp(self):
        """Настройка перед каждым тестом"""
        self.repository = InMemoryTodoRepository()
    
    def test_create_todo(self):
        """Тест создания задачи"""
        todo = Todo(title="Тестовая задача", description="Описание")
        created_todo = self.repository.create(todo)
        
        self.assertEqual(created_todo.id, 1)
        self.assertEqual(created_todo.title, "Тестовая задача")
        self.assertEqual(created_todo.description, "Описание")
    
    def test_get_by_id_existing(self):
        """Тест получения существующей задачи по ID"""
        todo = Todo(title="Тестовая задача")
        created_todo = self.repository.create(todo)
        
        retrieved_todo = self.repository.get_by_id(created_todo.id)
        
        self.assertEqual(retrieved_todo, created_todo)
    
    def test_get_by_id_not_existing(self):
        """Тест получения несуществующей задачи по ID"""
        retrieved_todo = self.repository.get_by_id(999)
        
        self.assertIsNone(retrieved_todo)
    
    def test_get_all_empty(self):
        """Тест получения всех задач из пустого репозитория"""
        todos = self.repository.get_all()
        
        self.assertEqual(len(todos), 0)
    
    def test_get_all_with_todos(self):
        """Тест получения всех задач"""
        todo1 = Todo(title="Задача 1")
        todo2 = Todo(title="Задача 2")
        
        self.repository.create(todo1)
        self.repository.create(todo2)
        
        todos = self.repository.get_all()
        
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].title, "Задача 1")
        self.assertEqual(todos[1].title, "Задача 2")
    
    def test_update_existing_todo(self):
        """Тест обновления существующей задачи"""
        todo = Todo(title="Старый заголовок")
        created_todo = self.repository.create(todo)
        
        created_todo.title = "Новый заголовок"
        updated_todo = self.repository.update(created_todo)
        
        self.assertEqual(updated_todo.title, "Новый заголовок")
        
        # Проверяем, что изменения сохранились
        retrieved_todo = self.repository.get_by_id(created_todo.id)
        self.assertEqual(retrieved_todo.title, "Новый заголовок")
    
    def test_update_not_existing_todo(self):
        """Тест обновления несуществующей задачи"""
        todo = Todo(id=999, title="Несуществующая задача")
        
        with self.assertRaises(ValueError):
            self.repository.update(todo)
    
    def test_delete_existing_todo(self):
        """Тест удаления существующей задачи"""
        todo = Todo(title="Тестовая задача")
        created_todo = self.repository.create(todo)
        
        success = self.repository.delete(created_todo.id)
        
        self.assertTrue(success)
        
        # Проверяем, что задача удалена
        retrieved_todo = self.repository.get_by_id(created_todo.id)
        self.assertIsNone(retrieved_todo)
    
    def test_delete_not_existing_todo(self):
        """Тест удаления несуществующей задачи"""
        success = self.repository.delete(999)
        
        self.assertFalse(success)
    
    def test_get_by_status(self):
        """Тест получения задач по статусу"""
        todo1 = Todo(title="Задача 1")
        todo2 = Todo(title="Задача 2")
        todo3 = Todo(title="Задача 3")
        
        self.repository.create(todo1)
        self.repository.create(todo2)
        self.repository.create(todo3)
        
        # Отмечаем одну задачу как выполненную
        todo2.mark_as_completed()
        self.repository.update(todo2)
        
        # Получаем задачи по статусу
        pending_todos = self.repository.get_by_status("pending")
        completed_todos = self.repository.get_by_status("completed")
        
        self.assertEqual(len(pending_todos), 2)
        self.assertEqual(len(completed_todos), 1)
        self.assertEqual(completed_todos[0].title, "Задача 2")
    
    def test_auto_increment_id(self):
        """Тест автоинкремента ID"""
        todo1 = Todo(title="Задача 1")
        todo2 = Todo(title="Задача 2")
        todo3 = Todo(title="Задача 3")
        
        created1 = self.repository.create(todo1)
        created2 = self.repository.create(todo2)
        created3 = self.repository.create(todo3)
        
        self.assertEqual(created1.id, 1)
        self.assertEqual(created2.id, 2)
        self.assertEqual(created3.id, 3)
    
    def test_repository_isolation(self):
        """Тест изоляции репозиториев"""
        repo1 = InMemoryTodoRepository()
        repo2 = InMemoryTodoRepository()
        
        todo = Todo(title="Тестовая задача")
        created_in_repo1 = repo1.create(todo)
        
        # Задача должна быть доступна только в repo1
        self.assertIsNotNone(repo1.get_by_id(created_in_repo1.id))
        self.assertIsNone(repo2.get_by_id(created_in_repo1.id))


if __name__ == "__main__":
    unittest.main()
