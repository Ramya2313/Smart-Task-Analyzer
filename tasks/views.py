# tasks/views.py

from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import render
from .models import Task
from .scoring import get_tasks_with_scores
# Assuming you created tasks/serializers.py:
from .serializers import TaskSerializer 

class TaskViewSet(viewsets.ModelViewSet):
    """
    A ViewSet for viewing and editing Task instances (CRUD operations).
    Maps to /api/tasks/
    """
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

class TaskAnalyzerViewSet(viewsets.ViewSet):
    """
    A simple ViewSet for analyzing and scoring tasks.
    Maps to /api/analyzer/score/
    """
    # GET /api/analyzer/score/
    @action(detail=False, methods=['get'])
    def score(self, request):
        """Returns all tasks with their calculated complexity scores."""
        scored_tasks = get_tasks_with_scores()
        return Response(scored_tasks)

def frontend_view(request):
    """Simple view to serve the frontend index.html."""
    return render(request, 'index.html')