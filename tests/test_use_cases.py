"""
Tests for Use Cases Layer

Тесты для сценариев использования и бизнес-логики.
"""

import unittest
from unittest.mock import Mock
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


class TestCreateTodoUseCase(unittest.TestCase):
    """Тесты для сценария создания задачи"""
    
    def setUp(self):
        self.mock_repository = Mock()
        self.use_case = CreateTodoUseCase(self.mock_repository)
    
    def test_create_todo_success(self):
        """Тест успешного создания задачи"""
        # Arrange
        title = "Тестовая задача"
        description = "Описание"
        expected_todo = Todo(id=1, title=title, description=description)
        self.mock_repository.create.return_value = expected_todo
        
        # Act
        result = self.use_case.execute(title, description)
        
        # Assert
        self.mock_repository.create.assert_called_once()
        self.assertEqual(result, expected_todo)
    
    def test_create_todo_with_empty_title_raises_error(self):
        """Тест создания задачи с пустым заголовком"""
        with self.assertRaises(ValueError):
            self.use_case.execute("", "Описание")


class TestGetTodoUseCase(unittest.TestCase):
    """Тесты для сценария получения задачи"""
    
    def setUp(self):
        self.mock_repository = Mock()
        self.use_case = GetTodoUseCase(self.mock_repository)
    
    def test_get_todo_success(self):
        """Тест успешного получения задачи"""
        # Arrange
        todo_id = 1
        expected_todo = Todo(id=todo_id, title="Тестовая задача")
        self.mock_repository.get_by_id.return_value = expected_todo
        
        # Act
        result = self.use_case.execute(todo_id)
        
        # Assert
        self.mock_repository.get_by_id.assert_called_once_with(todo_id)
        self.assertEqual(result, expected_todo)
    
    def test_get_todo_not_found(self):
        """Тест получения несуществующей задачи"""
        # Arrange
        todo_id = 999
        self.mock_repository.get_by_id.return_value = None
        
        # Act
        result = self.use_case.execute(todo_id)
        
        # Assert
        self.assertIsNone(result)


class TestGetAllTodosUseCase(unittest.TestCase):
    """Тесты для сценария получения всех задач"""
    
    def setUp(self):
        self.mock_repository = Mock()
        self.use_case = GetAllTodosUseCase(self.mock_repository)
    
    def test_get_all_todos_success(self):
        """Тест успешного получения всех задач"""
        # Arrange
        expected_todos = [
            Todo(id=1, title="Задача 1"),
            Todo(id=2, title="Задача 2")
        ]
        self.mock_repository.get_all.return_value = expected_todos
        
        # Act
        result = self.use_case.execute()
        
        # Assert
        self.mock_repository.get_all.assert_called_once()
        self.assertEqual(result, expected_todos)


class TestUpdateTodoUseCase(unittest.TestCase):
    """Тесты для сценария обновления задачи"""
    
    def setUp(self):
        self.mock_repository = Mock()
        self.use_case = UpdateTodoUseCase(self.mock_repository)
    
    def test_update_todo_success(self):
        """Тест успешного обновления задачи"""
        # Arrange
        todo_id = 1
        existing_todo = Todo(id=todo_id, title="Старый заголовок")
        updated_todo = Todo(id=todo_id, title="Новый заголовок")
        
        self.mock_repository.get_by_id.return_value = existing_todo
        self.mock_repository.update.return_value = updated_todo
        
        # Act
        result = self.use_case.execute(todo_id, "Новый заголовок")
        
        # Assert
        self.mock_repository.get_by_id.assert_called_once_with(todo_id)
        self.mock_repository.update.assert_called_once()
        self.assertEqual(result, updated_todo)
    
    def test_update_todo_not_found(self):
        """Тест обновления несуществующей задачи"""
        # Arrange
        todo_id = 999
        self.mock_repository.get_by_id.return_value = None
        
        # Act
        result = self.use_case.execute(todo_id, "Новый заголовок")
        
        # Assert
        self.assertIsNone(result)
        self.mock_repository.update.assert_not_called()


class TestMarkTodoCompletedUseCase(unittest.TestCase):
    """Тесты для сценария отметки задачи как выполненной"""
    
    def setUp(self):
        self.mock_repository = Mock()
        self.use_case = MarkTodoCompletedUseCase(self.mock_repository)
    
    def test_mark_completed_success(self):
        """Тест успешной отметки задачи как выполненной"""
        # Arrange
        todo_id = 1
        todo = Todo(id=todo_id, title="Тестовая задача")
        self.mock_repository.get_by_id.return_value = todo
        self.mock_repository.update.return_value = todo
        
        # Act
        result = self.use_case.execute(todo_id)
        
        # Assert
        self.assertEqual(result.status, TodoStatus.COMPLETED)
        self.mock_repository.update.assert_called_once()
    
    def test_mark_completed_not_found(self):
        """Тест отметки несуществующей задачи"""
        # Arrange
        todo_id = 999
        self.mock_repository.get_by_id.return_value = None
        
        # Act
        result = self.use_case.execute(todo_id)
        
        # Assert
        self.assertIsNone(result)
        self.mock_repository.update.assert_not_called()


class TestDeleteTodoUseCase(unittest.TestCase):
    """Тесты для сценария удаления задачи"""
    
    def setUp(self):
        self.mock_repository = Mock()
        self.use_case = DeleteTodoUseCase(self.mock_repository)
    
    def test_delete_todo_success(self):
        """Тест успешного удаления задачи"""
        # Arrange
        todo_id = 1
        self.mock_repository.delete.return_value = True
        
        # Act
        result = self.use_case.execute(todo_id)
        
        # Assert
        self.mock_repository.delete.assert_called_once_with(todo_id)
        self.assertTrue(result)
    
    def test_delete_todo_not_found(self):
        """Тест удаления несуществующей задачи"""
        # Arrange
        todo_id = 999
        self.mock_repository.delete.return_value = False
        
        # Act
        result = self.use_case.execute(todo_id)
        
        # Assert
        self.assertFalse(result)


class TestGetTodosByStatusUseCase(unittest.TestCase):
    """Тесты для сценария получения задач по статусу"""
    
    def setUp(self):
        self.mock_repository = Mock()
        self.use_case = GetTodosByStatusUseCase(self.mock_repository)
    
    def test_get_by_status_success(self):
        """Тест успешного получения задач по статусу"""
        # Arrange
        status = "completed"
        expected_todos = [
            Todo(id=1, title="Задача 1"),
            Todo(id=2, title="Задача 2")
        ]
        self.mock_repository.get_by_status.return_value = expected_todos
        
        # Act
        result = self.use_case.execute(status)
        
        # Assert
        self.mock_repository.get_by_status.assert_called_once_with(status)
        self.assertEqual(result, expected_todos)


if __name__ == "__main__":
    unittest.main()
