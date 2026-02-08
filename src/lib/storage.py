"""
TaskRepository class for in-memory storage of tasks.
"""
from typing import Dict, List, Optional
from src.models.task import Task


class TaskRepository:
    def __init__(self) -> None:
        """
        Creates a new TaskRepository instance with in-memory storage.
        Initializes an empty collection and ID counter.
        """
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, task: Task) -> int:
        """
        Adds a task to the repository with a unique ID.

        Args:
            task (Task): Task object to add to the repository

        Returns:
            int: The ID assigned to the task
        """
        task_id = self._next_id
        self._next_id += 1
        task.id = task_id
        self._tasks[task_id] = task
        return task_id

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
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        return self._tasks[task_id]

    def update_task(self, task_id: int, updated_task: Task) -> bool:
        """
        Updates an existing task in the repository.

        Args:
            task_id (int): ID of the task to update
            updated_task (Task): Updated task object to replace the existing one

        Returns:
            bool: True if task was updated successfully, False if task doesn't exist
        """
        if task_id not in self._tasks:
            return False
        updated_task.id = task_id  # Ensure ID remains the same
        self._tasks[task_id] = updated_task
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task from the repository by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted successfully, False if task doesn't exist
        """
        if task_id not in self._tasks:
            return False
        del self._tasks[task_id]
        return True

    def list_tasks(self) -> List[Task]:
        """
        Lists all tasks in the repository.

        Returns:
            list[Task]: List of all task objects in the repository
        """
        return list(self._tasks.values())

    def list_tasks_by_status(self, completed: bool) -> List[Task]:
        """
        Lists tasks filtered by completion status.

        Args:
            completed (bool):
                - True: Return only completed tasks
                - False: Return only incomplete tasks

        Returns:
            list[Task]: List of task objects matching the status criteria
        """
        return [task for task in self._tasks.values() if task.completed == completed]