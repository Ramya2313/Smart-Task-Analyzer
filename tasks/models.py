# tasks/models.py

from django.db import models

class Task(models.Model):
    """
    Represents a task item to be analyzed and scored.
    """
    # Required fields
    title = models.CharField(max_length=200, help_text="A short, descriptive name for the task.")
    description = models.TextField(blank=True, help_text="Detailed explanation of the task's requirements.")
    
    # Fields used for scoring
    # We use an integer for priority: 1=Low, 2=Medium, 3=High
    priority = models.IntegerField(
        default=1, 
        choices=[(1, 'Low'), (2, 'Medium'), (3, 'High')],
        help_text="Importance of the task (1-3)."
    ) 
    
    # Estimated time in hours (can be a fraction)
    estimated_time = models.FloatField(
        default=0.0,
        help_text="Estimated time in hours needed to complete the task."
    ) 
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-priority', 'estimated_time'] # Default ordering for lists

    def __str__(self):
        return self.title