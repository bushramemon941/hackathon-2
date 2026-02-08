# Storage Interface Contract

## Overview
This document specifies the interface contract for the in-memory storage layer in the Console Todo Application.

## TaskRepository Class Interface

### Constructor
```python
def __init__(self) -> None:
    """
    Creates a new TaskRepository instance with in-memory storage.
    Initializes an empty collection and ID counter.
    """
```

### Properties
- `_tasks: dict[int, Task]` - Internal dictionary mapping task IDs to Task objects
- `_next_id: int` - Counter for generating unique IDs, starts at 1

### Methods

```python
def add_task(self, task: Task) -> int:
    """
    Adds a task to the repository with a unique ID.
    
    Args:
        task (Task): Task object to add to the repository
        
    Returns:
        int: The ID assigned to the task
    """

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

def update_task(self, task_id: int, updated_task: Task) -> bool:
    """
    Updates an existing task in the repository.
    
    Args:
        task_id (int): ID of the task to update
        updated_task (Task): Updated task object to replace the existing one
        
    Returns:
        bool: True if task was updated successfully, False if task doesn't exist
    """

def delete_task(self, task_id: int) -> bool:
    """
    Deletes a task from the repository by its ID.
    
    Args:
        task_id (int): ID of the task to delete
        
    Returns:
        bool: True if task was deleted successfully, False if task doesn't exist
    """

def list_tasks(self) -> list[Task]:
    """
    Lists all tasks in the repository.
    
    Returns:
        list[Task]: List of all task objects in the repository
    """

def list_tasks_by_status(self, completed: bool) -> list[Task]:
    """
    Lists tasks filtered by completion status.
    
    Args:
        completed (bool): 
            - True: Return only completed tasks
            - False: Return only incomplete tasks
            
    Returns:
        list[Task]: List of task objects matching the status criteria
    """
```

## In-Memory Storage Behavior
- All data is stored in Python's built-in data structures (dict, list)
- Data persists only as long as the application is running
- Data is lost when the application terminates
- Thread-safety is not required for this single-user console application