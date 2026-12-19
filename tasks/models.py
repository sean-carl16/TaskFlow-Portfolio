from django.db import models
from django.conf import settings

# Task model
class Task(models.Model):
    # Array of Tuples for Priority choices
    PRIORITY_CHOICES = [
        # (stored_value, display_label)
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High"),
    ]

    # Owner Field
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks"
    )

    # Character data type
    title = models.CharField(max_length=200)

    # Text field data type
    description = models.TextField(blank=True)

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default="Medium"
    )

    # Boolean data type
    completed = models.BooleanField(default=False)

    # DateTime data type for when a record is created.
    created_at = models.DateTimeField(auto_now_add=True)

    # Defines an object's human-readable string representation.
    # Similar to toString()
    def __str__(self):
        return self.title