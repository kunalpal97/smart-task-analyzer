# backend/tasks/models.py
from django.db import models

class Task(models.Model):
    """
    Task model representing a single unit of work.

    Fields:
    - title: short description
    - due_date: ISO date string stored as DateField (nullable)
    - estimated_hours: float effort estimate (nullable)
    - importance: integer 1-10 (default 5)
    - dependencies: JSON list of task IDs (default empty list)
    """
    title = models.CharField(max_length=255)
    due_date = models.DateField(null=True, blank=True)
    estimated_hours = models.FloatField(null=True, blank=True)
    importance = models.IntegerField(default=5)
    dependencies = models.JSONField(default=list, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id or '?'} - {self.title}"
