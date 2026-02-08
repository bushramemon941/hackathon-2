# Quickstart Guide: Console Todo Application

## Overview
This guide provides instructions for setting up and running the Python command-line Todo application with in-memory storage.

## Prerequisites
- Python 3.13 or higher
- pip (usually comes with Python)
- Terminal or command prompt

## Setup Instructions

### 1. Clone or Download the Project
```bash
# If using a repository
git clone <repository-url>
cd <project-directory>
```

### 2. Install Dependencies
The application uses only Python built-in libraries, so no additional installation is required:
```bash
# No installation needed - only uses Python standard library
```

## Running the Application

### 1. Navigate to the Project Directory
```bash
cd <project-root-directory>
```

### 2. Run the Application
```bash
python src/cli/todo_app.py
```

## Using the Application

Once the application starts, you'll see a menu with the following options:

1. **Add Task**: Creates a new task with a title and optional description
2. **View Tasks**: Shows all tasks with their status and creation timestamp
3. **Update Task**: Modifies an existing task's title or description
4. **Delete Task**: Removes a task from the list
5. **Mark Task Complete**: Changes a task's status to completed
6. **Exit**: Quits the application

### Example Usage:
1. Select "Add Task" to create a new task
2. Enter a title (required) and description (optional)
3. Use "View Tasks" to see your task list
4. Use other options to manage your tasks

## Important Notes

- All data is stored in memory only and will be lost when the application exits
- Tasks are assigned sequential IDs starting from 1
- Completed tasks remain in the list but show as "Completed"
- The application is single-user and runs in console mode only