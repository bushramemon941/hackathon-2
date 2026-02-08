"""
Integration tests for complete user workflows.
"""
import pytest
from src.models.task import Task
from src.services.task_service import TaskService
from src.lib.storage import TaskRepository


class TestEndToEndWorkflows:
    def test_full_crud_workflow(self):
        """Test a complete workflow: add, view, update, mark complete, delete."""
        # Setup
        repo = TaskRepository()
        service = TaskService(repo)
        
        # 1. Add tasks
        task1_id = service.add_task("Buy groceries", "Need to buy milk and bread")
        task2_id = service.add_task("Finish report", "Complete the monthly report")
        
        # 2. View tasks (list all)
        all_tasks = service.list_tasks()
        assert len(all_tasks) == 2
        titles = {task.title for task in all_tasks}
        assert titles == {"Buy groceries", "Finish report"}
        
        # 3. View tasks (filter incomplete)
        incomplete_tasks = service.list_tasks(completed=False)
        assert len(incomplete_tasks) == 2
        incomplete_titles = {task.title for task in incomplete_tasks}
        assert incomplete_titles == {"Buy groceries", "Finish report"}
        
        # 4. Update a task
        success = service.update_task(task1_id, "Buy groceries and cook dinner", "Need to buy ingredients for cooking")
        assert success is True
        
        # Verify update
        updated_task = service.get_task(task1_id)
        assert updated_task.title == "Buy groceries and cook dinner"
        assert updated_task.description == "Need to buy ingredients for cooking"
        
        # 5. Mark a task complete
        complete_success = service.mark_task_complete(task2_id)
        assert complete_success is True
        
        # Verify completion
        completed_task = service.get_task(task2_id)
        assert completed_task.completed is True
        
        # 6. View tasks (filter complete)
        complete_tasks = service.list_tasks(completed=True)
        assert len(complete_tasks) == 1
        assert complete_tasks[0].title == "Finish report"
        
        # 7. Delete a task
        delete_success = service.delete_task(task1_id)
        assert delete_success is True
        
        # Verify deletion
        remaining_tasks = service.list_tasks()
        assert len(remaining_tasks) == 1
        assert remaining_tasks[0].title == "Finish report"
        
        # 8. Try to access deleted task (should fail)
        with pytest.raises(KeyError):
            service.get_task(task1_id)

    def test_add_and_view_tasks_workflow(self):
        """Test the add and view tasks workflow from User Story 1."""
        repo = TaskRepository()
        service = TaskService(repo)
        
        # Add multiple tasks
        task1_id = service.add_task("Task 1", "Description for task 1")
        task2_id = service.add_task("Task 2", "Description for task 2")
        task3_id = service.add_task("Task 3")  # Without description
        
        # View all tasks
        all_tasks = service.list_tasks()
        assert len(all_tasks) == 3
        
        # Verify each task has correct properties
        task_dict = {task.id: task for task in all_tasks}
        
        assert task_dict[task1_id].title == "Task 1"
        assert task_dict[task1_id].description == "Description for task 1"
        assert task_dict[task1_id].completed is False
        
        assert task_dict[task2_id].title == "Task 2"
        assert task_dict[task2_id].description == "Description for task 2"
        assert task_dict[task2_id].completed is False
        
        assert task_dict[task3_id].title == "Task 3"
        assert task_dict[task3_id].description is None
        assert task_dict[task3_id].completed is False

    def test_update_and_complete_tasks_workflow(self):
        """Test the update and complete tasks workflow from User Story 2."""
        repo = TaskRepository()
        service = TaskService(repo)
        
        # Add a task
        task_id = service.add_task("Original Task", "Original Description")
        
        # Verify initial state
        initial_task = service.get_task(task_id)
        assert initial_task.title == "Original Task"
        assert initial_task.description == "Original Description"
        assert initial_task.completed is False
        
        # Update the task
        update_success = service.update_task(task_id, "Updated Task", "Updated Description")
        assert update_success is True
        
        # Verify update
        updated_task = service.get_task(task_id)
        assert updated_task.title == "Updated Task"
        assert updated_task.description == "Updated Description"
        
        # Mark as complete
        complete_success = service.mark_task_complete(task_id)
        assert complete_success is True
        
        # Verify completion
        completed_task = service.get_task(task_id)
        assert completed_task.completed is True

    def test_delete_tasks_workflow(self):
        """Test the delete tasks workflow from User Story 3."""
        repo = TaskRepository()
        service = TaskService(repo)
        
        # Add multiple tasks
        task1_id = service.add_task("Task 1", "Description 1")
        task2_id = service.add_task("Task 2", "Description 2")
        task3_id = service.add_task("Task 3", "Description 3")
        
        # Verify all tasks exist
        all_tasks = service.list_tasks()
        assert len(all_tasks) == 3
        
        # Delete one task
        delete_success = service.delete_task(task2_id)
        assert delete_success is True
        
        # Verify task was deleted
        remaining_tasks = service.list_tasks()
        assert len(remaining_tasks) == 2
        remaining_titles = {task.title for task in remaining_tasks}
        assert remaining_titles == {"Task 1", "Task 3"}
        
        # Verify other tasks still exist
        task1 = service.get_task(task1_id)
        assert task1.title == "Task 1"
        
        task3 = service.get_task(task3_id)
        assert task3.title == "Task 3"
        
        # Verify deleted task no longer exists
        with pytest.raises(KeyError):
            service.get_task(task2_id)