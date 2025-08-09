"""
Tests for Entities Layer

Тесты для бизнес-объектов и бизнес-правил.
"""

import unittest
from datetime import datetime
from entities.todo import Todo, TodoStatus


class TestTodoEntity(unittest.TestCase):
    """Тесты для сущности Todo"""
    
    def test_create_todo_with_valid_data(self):
        """Тест создания задачи с валидными данными"""
        todo = Todo(title="Тестовая задача", description="Описание")
        
        self.assertEqual(todo.title, "Тестовая задача")
        self.assertEqual(todo.description, "Описание")
        self.assertEqual(todo.status, TodoStatus.PENDING)
        self.assertIsNotNone(todo.created_at)
        self.assertIsNotNone(todo.updated_at)
    
    def test_create_todo_with_empty_title_raises_error(self):
        """Тест создания задачи с пустым заголовком"""
        with self.assertRaises(ValueError):
            Todo(title="")
        
        with self.assertRaises(ValueError):
            Todo(title="   ")
    
    def test_mark_as_completed(self):
        """Тест отметки задачи как выполненной"""
        todo = Todo(title="Тестовая задача")
        todo.mark_as_completed()
        
        self.assertEqual(todo.status, TodoStatus.COMPLETED)
        self.assertTrue(todo.is_completed())
    
    def test_mark_as_in_progress(self):
        """Тест отметки задачи как выполняемой"""
        todo = Todo(title="Тестовая задача")
        todo.mark_as_in_progress()
        
        self.assertEqual(todo.status, TodoStatus.IN_PROGRESS)
    
    def test_cancel_todo(self):
        """Тест отмены задачи"""
        todo = Todo(title="Тестовая задача")
        todo.cancel()
        
        self.assertEqual(todo.status, TodoStatus.CANCELLED)
        self.assertTrue(todo.is_cancelled())
    
    def test_todo_string_representation(self):
        """Тест строкового представления задачи"""
        todo = Todo(id=1, title="Тестовая задача")
        expected = "Todo(id=1, title='Тестовая задача', status=pending)"
        
        self.assertEqual(str(todo), expected)
    
    def test_todo_with_custom_dates(self):
        """Тест создания задачи с пользовательскими датами"""
        created_at = datetime(2023, 1, 1, 12, 0, 0)
        updated_at = datetime(2023, 1, 2, 12, 0, 0)
        
        todo = Todo(
            title="Тестовая задача",
            created_at=created_at,
            updated_at=updated_at
        )
        
        self.assertEqual(todo.created_at, created_at)
        self.assertEqual(todo.updated_at, updated_at)


if __name__ == "__main__":
    unittest.main()
