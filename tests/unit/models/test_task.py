"""
Unit tests for the Task model validation.
"""
import pytest
from datetime import datetime
from src.models.task import Task


class TestTask:
    def test_task_creation_with_valid_data(self):
        """Test creating a task with valid title and description."""
        title = "Test Task"
        description = "This is a test task"
        
        task = Task(title, description)
        
        assert task.title == title
        assert task.description == description
        assert task.completed is False
        assert isinstance(task.created_at, datetime)
        assert task.id == 0  # Will be set by repository

    def test_task_creation_without_description(self):
        """Test creating a task with only a title."""
        title = "Test Task"
        
        task = Task(title)
        
        assert task.title == title
        assert task.description is None
        assert task.completed is False

    def test_task_creation_empty_title_raises_error(self):
        """Test that creating a task with an empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title must not be empty"):
            Task("", "Description")

    def test_task_creation_none_title_raises_error(self):
        """Test that creating a task with a None title raises ValueError."""
        with pytest.raises(ValueError, match="Title must not be empty"):
            Task(None, "Description")

    def test_task_title_exceeds_max_length_raises_error(self):
        """Test that creating a task with title exceeding 200 chars raises ValueError."""
        long_title = "A" * 201  # 201 characters
        
        with pytest.raises(ValueError, match="Title must not exceed 200 characters"):
            Task(long_title, "Description")

    def test_task_description_exceeds_max_length_raises_error(self):
        """Test that creating a task with description exceeding 1000 chars raises ValueError."""
        long_description = "A" * 1001  # 1001 characters
        
        with pytest.raises(ValueError, match="Description must not exceed 1000 characters"):
            Task("Title", long_description)

    def test_mark_complete_sets_completed_flag(self):
        """Test that mark_complete method sets the completed flag to True."""
        task = Task("Test Task")
        
        assert task.completed is False
        task.mark_complete()
        assert task.completed is True

    def test_update_title_with_valid_input(self):
        """Test updating task title with valid input."""
        task = Task("Old Title")
        new_title = "New Title"
        
        task.update_title(new_title)
        
        assert task.title == new_title

    def test_update_title_with_invalid_input_raises_error(self):
        """Test that updating title with invalid input raises ValueError."""
        task = Task("Old Title")
        invalid_title = ""
        
        with pytest.raises(ValueError, match="Title must not be empty"):
            task.update_title(invalid_title)

    def test_update_description_with_valid_input(self):
        """Test updating task description with valid input."""
        task = Task("Title", "Old Description")
        new_description = "New Description"
        
        task.update_description(new_description)
        
        assert task.description == new_description

    def test_update_description_with_none(self):
        """Test updating task description with None."""
        task = Task("Title", "Old Description")
        
        task.update_description(None)
        
        assert task.description is None

    def test_update_description_with_long_input_raises_error(self):
        """Test that updating description with too long input raises ValueError."""
        task = Task("Title", "Old Description")
        long_description = "A" * 1001  # 1001 characters
        
        with pytest.raises(ValueError, match="Description must not exceed 1000 characters"):
            task.update_description(long_description)

    def test_to_dict_returns_correct_format(self):
        """Test that to_dict returns the correct dictionary format."""
        title = "Test Task"
        description = "Test Description"
        task = Task(title, description)
        task.id = 1  # Manually set ID for testing
        
        result = task.to_dict()
        
        expected = {
            'id': 1,
            'title': title,
            'description': description,
            'created_at': task.created_at.isoformat(),
            'completed': False
        }
        
        assert result == expected

    def test_str_returns_formatted_string(self):
        """Test that __str__ returns a properly formatted string."""
        title = "Test Task"
        description = "Test Description"
        task = Task(title, description)
        task.id = 1  # Manually set ID for testing

        result = str(task)

        # Check that the string contains key elements
        assert "INCOMPLETE" in result  # Uncompleted task indicator
        assert "1." in result  # ID
        assert title in result
        assert description in result

    def test_str_returns_formatted_string_when_completed(self):
        """Test that __str__ returns a properly formatted string when task is completed."""
        title = "Test Task"
        description = "Test Description"
        task = Task(title, description)
        task.id = 1  # Manually set ID for testing
        task.completed = True  # Manually mark as completed

        result = str(task)

        # Check that the string contains key elements
        assert "COMPLETED" in result  # Completed task indicator
        assert "1." in result  # ID
        assert title in result
        assert description in result

    def test_update_methods_modify_properties_correctly(self):
        """Test that update methods modify task properties correctly."""
        task = Task("Original Title", "Original Description")
        task.id = 1  # Manually set ID for testing

        # Test updating title
        new_title = "New Title"
        task.update_title(new_title)
        assert task.title == new_title

        # Test updating description
        new_description = "New Description"
        task.update_description(new_description)
        assert task.description == new_description

    def test_update_methods_validate_new_values(self):
        """Test that update methods validate new values."""
        task = Task("Original Title", "Original Description")

        # Test updating with invalid title
        with pytest.raises(ValueError, match="Title must not be empty"):
            task.update_title("")

        # Test updating with too long title
        with pytest.raises(ValueError, match="Title must not exceed 200 characters"):
            task.update_title("A" * 201)

        # Test updating with too long description
        with pytest.raises(ValueError, match="Description must not exceed 1000 characters"):
            task.update_description("A" * 1001)