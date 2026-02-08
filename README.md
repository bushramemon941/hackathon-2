# Console Todo Application

A Python command-line Todo application that stores tasks in memory only. The application follows a layered architecture with clear separation of concerns between UI, service, and data model layers.

## Features

- Add tasks with title and optional description
- View all tasks with status and timestamp
- Update existing tasks (title/description)
- Delete tasks
- Mark tasks as complete

## Architecture

The application follows a layered architecture:

- **Models**: Data representation (Task entity)
- **Services**: Business logic (TaskService)
- **CLI**: User interface (TodoApp)
- **Lib**: Storage abstraction (TaskRepository)

## Requirements

- Python 3.13+

## Setup

1. Clone the repository
2. Navigate to the project directory
3. Run the application with: `python src/cli/todo_app.py`

## Usage

The application provides a menu-driven interface:

1. Add Task - Create a new task
2. View Tasks - List all tasks with their status
3. Update Task - Modify an existing task
4. Delete Task - Remove a task
5. Mark Task Complete - Change task status to complete
6. Exit - Quit the application

## Project Structure

```
src/
├── models/
│   └── task.py              # Task entity with validation
├── services/
│   └── task_service.py      # Business logic for task operations
├── cli/
│   └── todo_app.py          # Console UI and user interaction
└── lib/
    └── storage.py           # In-memory task repository

tests/
├── unit/
│   ├── models/
│   │   └── test_task.py
│   ├── services/
│   │   └── test_task_service.py
│   └── lib/
│       └── test_storage.py
├── integration/
│   └── test_end_to_end.py
└── fixtures/
    └── sample_tasks.py
```

## Testing

Run the tests using pytest:

```bash
cd G:\hackathon02
python -m pytest
```

## Notes

- All data is stored in memory only and will be lost when the application exits
- The application is single-user and runs in console mode only
- This is Phase I of a multi-phase project to evolve into a scalable AI-native cloud platform