# Data Model: Console Todo Application

## Overview
This document defines the data model for the Python command-line Todo application with in-memory storage.

## Entity: Task

### Fields
- **id** (int): Unique identifier for the task, auto-generated as sequential integer
- **title** (str): Required title of the task, minimum 1 character
- **description** (str | None): Optional description of the task, can be None
- **created_at** (datetime): Timestamp when task was created, automatically set on creation
- **completed** (bool): Status flag indicating if task is completed, defaults to False

### Validation Rules
- Title must not be empty or None
- Title length must be between 1 and 200 characters
- Description length must not exceed 1000 characters if provided
- ID must be unique within the application
- completed field must be boolean type

### State Transitions
- Initial state: completed = False
- Transition to completed: completed = True (via mark complete operation)
- No reverse transition (completed tasks remain completed)

### Relationships
- No relationships with other entities in this Phase I implementation

## Entity: TaskRepository (Virtual)

### Purpose
Virtual entity representing the in-memory storage mechanism

### Attributes
- **tasks** (dict[int, Task]): Dictionary mapping task IDs to Task objects
- **next_id** (int): Counter for generating unique IDs, starts at 1

### Operations
- Add task to repository
- Retrieve task by ID
- Update task in repository
- Delete task from repository
- List all tasks
- List tasks by completion status