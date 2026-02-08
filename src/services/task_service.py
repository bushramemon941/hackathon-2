"""
TaskService class providing business logic for task operations.
"""
from typing import List, Optional
from src.models.task import Task
from src.lib.storage import TaskRepository


class TaskService:
    def __init__(self, task_repository: TaskRepository) -> None:
        """
        Creates a new TaskService instance.

        Args:
            task_repository: Repository for storing and retrieving tasks
        """
        self.repository = task_repository

    def add_task(self, title: str, description: str = None) -> int:
        """
        Adds a new task to the repository.

        Args:
            title (str): Title of the task (1-200 characters)
            description (str, optional): Description of the task (up to 1000 characters)

        Returns:
            int: ID of the newly created task

        Raises:
            ValueError: If title is invalid
        """
        task = Task(title, description)
        return self.repository.add_task(task)

    def get_task(self, task_id: int) -> Task:
        """
        Retrieves a task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Task: The task object if found

        Raises:
            KeyError: If task with the given ID doesn't exist
        """
        return self.repository.get_task(task_id)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Updates an existing task's title or description.

        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if task was updated successfully, False if task doesn't exist
        """
        try:
            existing_task = self.repository.get_task(task_id)
            if title is not None:
                existing_task.update_title(title)
            if description is not None:
                existing_task.update_description(description)
            return self.repository.update_task(task_id, existing_task)
        except KeyError:
            return False

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted successfully, False if task doesn't exist
        """
        return self.repository.delete_task(task_id)

    def list_tasks(self, completed: bool = None) -> List[Task]:
        """
        Lists all tasks or filters by completion status.

        Args:
            completed (bool, optional):
                - None: Return all tasks
                - True: Return only completed tasks
                - False: Return only incomplete tasks

        Returns:
            list[Task]: List of task objects matching the criteria
        """
        if completed is None:
            return self.repository.list_tasks()
        else:
            return self.repository.list_tasks_by_status(completed)

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Marks a task as complete.

        Args:
            task_id (int): ID of the task to mark as complete

        Returns:
            bool: True if task was marked complete successfully, False if task doesn't exist
        """
        try:
            task = self.repository.get_task(task_id)
            task.mark_complete()
            return self.repository.update_task(task_id, task)
        except KeyError:
            return False