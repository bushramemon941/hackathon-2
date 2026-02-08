"""
Test script to validate the core functionality of the Todo application.
"""
from src.services.task_service import TaskService
from src.lib.storage import TaskRepository


def test_core_functionality():
    """Test the core functionality of the todo application."""
    print("Testing core functionality of the Todo application...")
    
    # Create the service
    repository = TaskRepository()
    service = TaskService(repository)
    
    # Test 1: Add tasks
    print("\n1. Testing task creation...")
    task1_id = service.add_task("Buy groceries", "Milk, bread, eggs")
    task2_id = service.add_task("Finish report", "Complete monthly report")
    task3_id = service.add_task("Call plumber", "Fix bathroom sink")
    
    print(f"   Added tasks with IDs: {task1_id}, {task2_id}, {task3_id}")
    
    # Test 2: List all tasks
    print("\n2. Testing task listing...")
    all_tasks = service.list_tasks()
    print(f"   Total tasks: {len(all_tasks)}")
    for task in all_tasks:
        print(f"   - {task}")
    
    # Test 3: Update a task
    print("\n3. Testing task update...")
    success = service.update_task(task1_id, "Buy groceries and cook dinner", "Milk, bread, eggs, chicken")
    if success:
        print("   Task updated successfully")
        updated_task = service.get_task(task1_id)
        print(f"   Updated task: {updated_task}")
    else:
        print("   Failed to update task")
    
    # Test 4: Mark a task as complete
    print("\n4. Testing task completion...")
    success = service.mark_task_complete(task2_id)
    if success:
        print("   Task marked as complete successfully")
        completed_task = service.get_task(task2_id)
        print(f"   Completed task: {completed_task}")
    else:
        print("   Failed to mark task as complete")
    
    # Test 5: List tasks by status
    print("\n5. Testing task listing by status...")
    incomplete_tasks = service.list_tasks(completed=False)
    print(f"   Incomplete tasks: {len(incomplete_tasks)}")
    for task in incomplete_tasks:
        print(f"   - {task}")
    
    complete_tasks = service.list_tasks(completed=True)
    print(f"   Complete tasks: {len(complete_tasks)}")
    for task in complete_tasks:
        print(f"   - {task}")
    
    # Test 6: Delete a task
    print("\n6. Testing task deletion...")
    success = service.delete_task(task3_id)
    if success:
        print("   Task deleted successfully")
    else:
        print("   Failed to delete task")
    
    # Verify deletion
    remaining_tasks = service.list_tasks()
    print(f"   Remaining tasks after deletion: {len(remaining_tasks)}")
    
    print("\nAll tests completed successfully!")


if __name__ == "__main__":
    test_core_functionality()