# Task Interface Contract

## Overview
This document specifies the interface contract for the Task entity in the Console Todo Application.

## Task Class Interface

### Properties
- `id: int` - Unique identifier for the task
- `title: str` - Title of the task (required, 1-200 characters)
- `description: str | None` - Optional description (up to 1000 characters)
- `created_at: datetime` - Timestamp of task creation
- `completed: bool` - Completion status (default: False)

### Constructor
```python
def __init__(self, title: str, description: str = None) -> None:
    """
    Creates a new Task instance.
    
    Args:
        title (str): Title of the task (1-200 characters)
        description (str, optional): Description of the task (up to 1000 characters)
        
    Raises:
        ValueError: If title is empty or exceeds 200 characters
        ValueError: If description exceeds 1000 characters
    """
```

### Methods
```python
def mark_complete(self) -> None:
    """Marks the task as completed by setting completed=True."""

def update_title(self, new_title: str) -> None:
    """Updates the task title after validation."""
    
def update_description(self, new_description: str) -> None:
    """Updates the task description after validation."""
    
def to_dict(self) -> dict:
    """Returns a dictionary representation of the task."""
    
def __str__(self) -> str:
    """Returns a string representation of the task for display."""
```

## Validation Rules
- Title must be 1-200 characters
- Description must be 0-1000 characters if provided
- ID is immutable after creation
- completed status can only change from False to True