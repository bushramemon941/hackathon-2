# Task Service Interface Contract

## Overview
This document specifies the interface contract for the TaskService in the Console Todo Application.

## TaskService Class Interface

### Constructor
```python
def __init__(self, task_repository) -> None:
    """
    Creates a new TaskService instance.
    
    Args:
        task_repository: Repository for storing and retrieving tasks
    """
```

### Methods

```python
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

def delete_task(self, task_id: int) -> bool:
    """
    Deletes a task by its ID.
    
    Args:
        task_id (int): ID of the task to delete
        
    Returns:
        bool: True if task was deleted successfully, False if task doesn't exist
    """

def list_tasks(self, completed: bool = None) -> list[Task]:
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

def mark_task_complete(self, task_id: int) -> bool:
    """
    Marks a task as complete.
    
    Args:
        task_id (int): ID of the task to mark as complete
        
    Returns:
        bool: True if task was marked complete successfully, False if task doesn't exist
    """
```

## Error Handling
- Methods should raise appropriate exceptions when invalid inputs are provided
- Methods should return False or raise exceptions when operations fail due to non-existent tasks
- All validation should happen before making changes to the repository