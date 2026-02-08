"""
Unit tests for TaskRepository functionality.
"""
import pytest
from src.lib.storage import TaskRepository
from src.models.task import Task


class TestTaskRepositoryAdd:
    def test_add_task_returns_correct_id(self):
        """Test that adding a task returns the correct ID."""
        repo = TaskRepository()
        task = Task("Test Task")

        task_id = repo.add_task(task)

        assert task_id == 1  # First task should get ID 1
        assert task.id == 1  # Task's ID should be updated

    def test_add_multiple_tasks_assigns_sequential_ids(self):
        """Test that adding multiple tasks assigns sequential IDs."""
        repo = TaskRepository()
        task1 = Task("Task 1")
        task2 = Task("Task 2")
        task3 = Task("Task 3")

        id1 = repo.add_task(task1)
        id2 = repo.add_task(task2)
        id3 = repo.add_task(task3)

        assert id1 == 1
        assert id2 == 2
        assert id3 == 3
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_added_task_can_be_retrieved(self):
        """Test that an added task can be retrieved by its ID."""
        repo = TaskRepository()
        original_task = Task("Test Task", "Test Description")

        task_id = repo.add_task(original_task)
        retrieved_task = repo.get_task(task_id)

        assert retrieved_task.id == original_task.id
        assert retrieved_task.title == original_task.title
        assert retrieved_task.description == original_task.description

    def test_add_task_increments_next_id_correctly(self):
        """Test that adding a task increments the next_id counter."""
        repo = TaskRepository()
        task = Task("Test Task")

        first_id = repo.add_task(task)
        second_task = Task("Another Task")
        second_id = repo.add_task(second_task)

        assert first_id == 1
        assert second_id == 2
        assert repo._next_id == 3  # Next ID should be 3


class TestTaskRepositoryGet:
    def test_get_existing_task_succeeds(self):
        """Test that getting an existing task succeeds."""
        repo = TaskRepository()
        task = Task("Test Task")
        task_id = repo.add_task(task)

        retrieved_task = repo.get_task(task_id)

        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title
        assert retrieved_task.description == task.description

    def test_get_nonexistent_task_raises_keyerror(self):
        """Test that getting a non-existent task raises KeyError."""
        repo = TaskRepository()

        with pytest.raises(KeyError, match="Task with ID 999 does not exist"):
            repo.get_task(999)


class TestTaskRepositoryList:
    def test_list_tasks_returns_all_tasks(self):
        """Test that list_tasks returns all added tasks."""
        repo = TaskRepository()
        task1 = Task("Task 1")
        task2 = Task("Task 2")
        task3 = Task("Task 3")

        repo.add_task(task1)
        repo.add_task(task2)
        repo.add_task(task3)

        tasks = repo.list_tasks()

        assert len(tasks) == 3
        # Check that all tasks are present (order may vary)
        titles = [task.title for task in tasks]
        assert "Task 1" in titles
        assert "Task 2" in titles
        assert "Task 3" in titles

    def test_list_tasks_empty_repo_returns_empty_list(self):
        """Test that list_tasks returns an empty list for an empty repository."""
        repo = TaskRepository()

        tasks = repo.list_tasks()

        assert tasks == []

    def test_list_tasks_by_status_filters_correctly(self):
        """Test that list_tasks_by_status filters tasks by completion status."""
        repo = TaskRepository()
        task1 = Task("Incomplete Task 1")
        task2 = Task("Incomplete Task 2")
        task3 = Task("Complete Task 1")
        task4 = Task("Complete Task 2")

        id1 = repo.add_task(task1)
        id2 = repo.add_task(task2)
        id3 = repo.add_task(task3)
        id4 = repo.add_task(task4)

        # Mark tasks 3 and 4 as complete
        task3.mark_complete()
        task4.mark_complete()
        repo.update_task(id3, task3)
        repo.update_task(id4, task4)

        incomplete_tasks = repo.list_tasks_by_status(completed=False)
        complete_tasks = repo.list_tasks_by_status(completed=True)

        assert len(incomplete_tasks) == 2
        assert len(complete_tasks) == 2

        # Verify the correct tasks are in each list
        incomplete_titles = {task.title for task in incomplete_tasks}
        complete_titles = {task.title for task in complete_tasks}

        assert incomplete_titles == {"Incomplete Task 1", "Incomplete Task 2"}
        assert complete_titles == {"Complete Task 1", "Complete Task 2"}


class TestTaskRepositoryUpdate:
    def test_update_existing_task_succeeds(self):
        """Test that updating an existing task succeeds."""
        repo = TaskRepository()
        original_task = Task("Original Title", "Original Description")
        task_id = repo.add_task(original_task)

        updated_task = Task("Updated Title", "Updated Description")
        updated_task.id = task_id  # Ensure the ID stays the same

        success = repo.update_task(task_id, updated_task)

        assert success is True
        retrieved_task = repo.get_task(task_id)
        assert retrieved_task.title == "Updated Title"
        assert retrieved_task.description == "Updated Description"

    def test_update_nonexistent_task_returns_false(self):
        """Test that updating a non-existent task returns False."""
        repo = TaskRepository()
        fake_task = Task("Fake Title", "Fake Description")

        success = repo.update_task(999, fake_task)

        assert success is False


class TestTaskRepositoryDelete:
    def test_delete_existing_task_succeeds(self):
        """Test that deleting an existing task succeeds."""
        repo = TaskRepository()
        task = Task("Task to Delete")
        task_id = repo.add_task(task)

        success = repo.delete_task(task_id)

        assert success is True
        # Verify the task is gone
        with pytest.raises(KeyError):
            repo.get_task(task_id)

    def test_delete_nonexistent_task_returns_false(self):
        """Test that deleting a non-existent task returns False."""
        repo = TaskRepository()

        success = repo.delete_task(999)

        assert success is False

    def test_delete_task_removes_it_from_repository(self):
        """Test that deleting a task actually removes it from the repository."""
        repo = TaskRepository()
        task1 = Task("Task 1")
        task2 = Task("Task 2")
        task3 = Task("Task 3")

        id1 = repo.add_task(task1)
        id2 = repo.add_task(task2)
        id3 = repo.add_task(task3)

        # Delete task2
        repo.delete_task(id2)

        # Verify other tasks still exist
        assert repo.get_task(id1).title == "Task 1"
        assert repo.get_task(id3).title == "Task 3"

        # Verify deleted task is gone
        with pytest.raises(KeyError):
            repo.get_task(id2)