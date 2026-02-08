"""
Task model representing a single todo item with validation.
"""
from datetime import datetime
from typing import Optional


class Task:
    def __init__(self, title: str, description: Optional[str] = None):
        """
        Creates a new Task instance.

        Args:
            title (str): Title of the task (1-200 characters)
            description (str, optional): Description of the task (up to 1000 characters)

        Raises:
            ValueError: If title is empty or exceeds 200 characters
            ValueError: If description exceeds 1000 characters
        """
        self._validate_inputs(title, description)
        self.id: int = 0  # Will be set by the repository
        self.title: str = title
        self.description: Optional[str] = description
        self.created_at: datetime = datetime.now()
        self.completed: bool = False

    def _validate_inputs(self, title: str, description: Optional[str]) -> None:
        """Validates the inputs for the task."""
        if not title or len(title) == 0:
            raise ValueError("Title must not be empty")
        if len(title) > 200:
            raise ValueError(f"Title must not exceed 200 characters, got {len(title)}")
        if description and len(description) > 1000:
            raise ValueError(f"Description must not exceed 1000 characters, got {len(description)}")

    def mark_complete(self) -> None:
        """Marks the task as completed by setting completed=True."""
        self.completed = True

    def update_title(self, new_title: str) -> None:
        """Updates the task title after validation."""
        self._validate_inputs(new_title, self.description)
        self.title = new_title

    def update_description(self, new_description: Optional[str]) -> None:
        """Updates the task description after validation."""
        self._validate_inputs(self.title, new_description)
        self.description = new_description

    def to_dict(self) -> dict:
        """Returns a dictionary representation of the task."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'created_at': self.created_at.isoformat(),
            'completed': self.completed
        }

    def __str__(self) -> str:
        """Returns a string representation of the task for display."""
        status = "COMPLETED" if self.completed else "INCOMPLETE"
        return f"[{status}] {self.id}. {self.title} - {self.description or 'No description'} ({self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"