"""
Unit tests for TaskService functionality.
"""
import pytest
from src.services.task_service import TaskService
from src.lib.storage import TaskRepository


class TestTaskServiceAddTask:
    def test_add_task_with_valid_title_and_description(self):
        """Test adding a task with valid title and description."""
        repo = TaskRepository()
        service = TaskService(repo)

        title = "Test Task"
        description = "Test Description"

        task_id = service.add_task(title, description)

        # Verify the task was added with correct ID
        assert task_id == 1

        # Verify the task exists in the repository
        task = repo.get_task(task_id)
        assert task.title == title
        assert task.description == description
        assert task.completed is False

    def test_add_task_with_only_title(self):
        """Test adding a task with only a title."""
        repo = TaskRepository()
        service = TaskService(repo)

        title = "Test Task"

        task_id = service.add_task(title)

        # Verify the task was added with correct ID
        assert task_id == 1

        # Verify the task exists in the repository
        task = repo.get_task(task_id)
        assert task.title == title
        assert task.description is None
        assert task.completed is False

    def test_add_task_with_empty_title_raises_value_error(self):
        """Test that adding a task with an empty title raises ValueError."""
        repo = TaskRepository()
        service = TaskService(repo)

        with pytest.raises(ValueError, match="Title must not be empty"):
            service.add_task("", "Description")

    def test_add_task_with_long_title_raises_value_error(self):
        """Test that adding a task with a long title raises ValueError."""
        repo = TaskRepository()
        service = TaskService(repo)
        long_title = "A" * 201  # 201 characters

        with pytest.raises(ValueError, match="Title must not exceed 200 characters"):
            service.add_task(long_title, "Description")

    def test_add_task_with_long_description_raises_value_error(self):
        """Test that adding a task with a long description raises ValueError."""
        repo = TaskRepository()
        service = TaskService(repo)
        long_description = "A" * 1001  # 1001 characters

        with pytest.raises(ValueError, match="Description must not exceed 1000 characters"):
            service.add_task("Valid Title", long_description)

    def test_add_multiple_tasks_assigns_sequential_ids(self):
        """Test that adding multiple tasks assigns sequential IDs."""
        repo = TaskRepository()
        service = TaskService(repo)

        id1 = service.add_task("Task 1", "Description 1")
        id2 = service.add_task("Task 2", "Description 2")
        id3 = service.add_task("Task 3", "Description 3")

        assert id1 == 1
        assert id2 == 2
        assert id3 == 3


class TestTaskServiceGetTask:
    def test_get_existing_task_succeeds(self):
        """Test that getting an existing task succeeds."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add a task first
        task_id = service.add_task("Test Task", "Test Description")

        # Retrieve the task
        task = service.get_task(task_id)

        assert task.id == task_id
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_get_nonexistent_task_raises_key_error(self):
        """Test that getting a non-existent task raises KeyError."""
        repo = TaskRepository()
        service = TaskService(repo)

        with pytest.raises(KeyError, match="Task with ID 999 does not exist"):
            service.get_task(999)


class TestTaskServiceUpdateTask:
    def test_update_task_title_succeeds(self):
        """Test that updating a task's title succeeds."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add a task first
        task_id = service.add_task("Original Title", "Original Description")

        # Update the task
        success = service.update_task(task_id, "New Title")

        assert success is True
        # Verify the update
        updated_task = repo.get_task(task_id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged

    def test_update_task_description_succeeds(self):
        """Test that updating a task's description succeeds."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add a task first
        task_id = service.add_task("Original Title", "Original Description")

        # Update the task
        success = service.update_task(task_id, description="New Description")

        assert success is True
        # Verify the update
        updated_task = repo.get_task(task_id)
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"

    def test_update_task_title_and_description_succeeds(self):
        """Test that updating both title and description succeeds."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add a task first
        task_id = service.add_task("Original Title", "Original Description")

        # Update the task
        success = service.update_task(task_id, "New Title", "New Description")

        assert success is True
        # Verify the update
        updated_task = repo.get_task(task_id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_nonexistent_task_returns_false(self):
        """Test that updating a non-existent task returns False."""
        repo = TaskRepository()
        service = TaskService(repo)

        success = service.update_task(999, "New Title", "New Description")

        assert success is False

    def test_update_task_with_invalid_title_raises_error(self):
        """Test that updating a task with an invalid title raises ValueError."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add a task first
        task_id = service.add_task("Original Title", "Original Description")

        # Attempt to update with an empty title
        with pytest.raises(ValueError, match="Title must not be empty"):
            service.update_task(task_id, "")


class TestTaskServiceDeleteTask:
    def test_delete_existing_task_succeeds(self):
        """Test that deleting an existing task succeeds."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add a task first
        task_id = service.add_task("Test Task", "Test Description")

        # Delete the task
        success = service.delete_task(task_id)

        assert success is True
        # Verify the task is gone
        with pytest.raises(KeyError):
            repo.get_task(task_id)

    def test_delete_nonexistent_task_returns_false(self):
        """Test that deleting a non-existent task returns False."""
        repo = TaskRepository()
        service = TaskService(repo)

        success = service.delete_task(999)

        assert success is False


class TestTaskServiceListTasks:
    def test_list_all_tasks_returns_all_tasks(self):
        """Test that listing all tasks returns all tasks."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add some tasks
        service.add_task("Task 1", "Description 1")
        service.add_task("Task 2", "Description 2")
        service.add_task("Task 3", "Description 3")

        # List all tasks
        tasks = service.list_tasks()

        assert len(tasks) == 3
        titles = {task.title for task in tasks}
        assert titles == {"Task 1", "Task 2", "Task 3"}

    def test_list_tasks_by_completion_status(self):
        """Test that listing tasks by completion status works correctly."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add some tasks
        id1 = service.add_task("Incomplete Task 1", "Description 1")
        id2 = service.add_task("Incomplete Task 2", "Description 2")
        id3 = service.add_task("Complete Task 1", "Description 3")
        id4 = service.add_task("Complete Task 2", "Description 4")

        # Mark some tasks as complete
        service.mark_task_complete(id3)
        service.mark_task_complete(id4)

        # List incomplete tasks
        incomplete_tasks = service.list_tasks(completed=False)
        assert len(incomplete_tasks) == 2
        incomplete_titles = {task.title for task in incomplete_tasks}
        assert incomplete_titles == {"Incomplete Task 1", "Incomplete Task 2"}

        # List complete tasks
        complete_tasks = service.list_tasks(completed=True)
        assert len(complete_tasks) == 2
        complete_titles = {task.title for task in complete_tasks}
        assert complete_titles == {"Complete Task 1", "Complete Task 2"}

    def test_list_tasks_empty_repository_returns_empty_list(self):
        """Test that listing tasks in an empty repository returns an empty list."""
        repo = TaskRepository()
        service = TaskService(repo)

        tasks = service.list_tasks()

        assert tasks == []


class TestTaskServiceMarkTaskComplete:
    def test_mark_task_complete_succeeds(self):
        """Test that marking a task as complete succeeds."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add a task first
        task_id = service.add_task("Test Task", "Test Description")

        # Verify it's initially incomplete
        task = repo.get_task(task_id)
        assert task.completed is False

        # Mark as complete
        success = service.mark_task_complete(task_id)

        assert success is True
        # Verify it's now complete
        updated_task = repo.get_task(task_id)
        assert updated_task.completed is True

    def test_mark_already_complete_task_still_succeeds(self):
        """Test that marking an already complete task still succeeds."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add a task first
        task_id = service.add_task("Test Task", "Test Description")

        # Mark as complete
        first_success = service.mark_task_complete(task_id)
        assert first_success is True

        # Mark as complete again
        second_success = service.mark_task_complete(task_id)

        assert second_success is True
        # Task should still be complete
        updated_task = repo.get_task(task_id)
        assert updated_task.completed is True

    def test_mark_nonexistent_task_returns_false(self):
        """Test that marking a non-existent task returns False."""
        repo = TaskRepository()
        service = TaskService(repo)

        success = service.mark_task_complete(999)

        assert success is False