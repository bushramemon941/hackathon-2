"""
Console Todo Application - Main CLI Interface
"""
import sys
import os
# Add the src directory to the path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.task_service import TaskService
from src.lib.storage import TaskRepository


class TodoApp:
    def __init__(self):
        self.repository = TaskRepository()
        self.service = TaskService(self.repository)

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("         CONSOLE TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Exit")
        print("-"*50)

    def get_user_choice(self):
        """Get and validate user's menu choice."""
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
                return None
        except KeyboardInterrupt:
            print("\n\nExiting application...")
            sys.exit(0)

    def run(self):
        """Main application loop."""
        print("Welcome to the Console Todo Application!")
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice is None:
                continue  # Invalid input, show menu again
            
            if choice == '1':
                self.handle_add_task()
            elif choice == '2':
                self.handle_view_tasks()
            elif choice == '3':
                self.handle_update_task()
            elif choice == '4':
                self.handle_delete_task()
            elif choice == '5':
                self.handle_mark_complete()
            elif choice == '6':
                print("Thank you for using the Console Todo Application!")
                break

    def handle_add_task(self):
        """Handle adding a new task."""
        print("\n--- ADD NEW TASK ---")
        title = input("Enter task title: ").strip()
        
        if not title:
            print("Task title cannot be empty!")
            return
            
        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:  # If empty, set to None
            description = None
        
        try:
            task_id = self.service.add_task(title, description)
            print(f"Task added successfully with ID: {task_id}")
        except ValueError as e:
            print(f"Error adding task: {e}")

    def handle_view_tasks(self):
        """Handle viewing tasks."""
        print("\n--- VIEW TASKS ---")
        print("Filter options:")
        print("1. All tasks")
        print("2. Incomplete tasks only")
        print("3. Completed tasks only")
        
        filter_choice = input("Choose filter (1-3): ").strip()
        
        if filter_choice == '1':
            tasks = self.service.list_tasks()
        elif filter_choice == '2':
            tasks = self.service.list_tasks(completed=False)
        elif filter_choice == '3':
            tasks = self.service.list_tasks(completed=True)
        else:
            print("Invalid choice, showing all tasks.")
            tasks = self.service.list_tasks()
        
        if not tasks:
            print("No tasks found.")
        else:
            print(f"\nFound {len(tasks)} task(s):")
            for task in tasks:
                print(f"  {task}")

    def handle_update_task(self):
        """Handle updating an existing task."""
        print("\n--- UPDATE TASK ---")
        try:
            task_id_str = input("Enter task ID to update: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return
        
        # Check if task exists
        try:
            current_task = self.service.get_task(task_id)
            print(f"Current task: {current_task}")
        except KeyError:
            print(f"Task with ID {task_id} does not exist.")
            return
        
        # Get new values (or keep current if nothing entered)
        new_title = input(f"Enter new title (current: '{current_task.title}', press Enter to keep current): ").strip()
        if not new_title:
            new_title = current_task.title
            
        new_description = input(f"Enter new description (current: '{current_task.description or 'None'}', press Enter to keep current): ").strip()
        if new_description == '':
            new_description = current_task.description
        
        # Perform update
        try:
            success = self.service.update_task(task_id, new_title, new_description)
            if success:
                print("Task updated successfully!")
            else:
                print("Failed to update task.")
        except ValueError as e:
            print(f"Error updating task: {e}")

    def handle_delete_task(self):
        """Handle deleting a task."""
        print("\n--- DELETE TASK ---")
        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return
        
        success = self.service.delete_task(task_id)
        if success:
            print(f"Task with ID {task_id} deleted successfully!")
        else:
            print(f"Task with ID {task_id} does not exist.")

    def handle_mark_complete(self):
        """Handle marking a task as complete."""
        print("\n--- MARK TASK COMPLETE ---")
        try:
            task_id_str = input("Enter task ID to mark complete: ").strip()
            task_id = int(task_id_str)
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return
        
        success = self.service.mark_task_complete(task_id)
        if success:
            print(f"Task with ID {task_id} marked as complete!")
        else:
            print(f"Task with ID {task_id} does not exist.")


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()