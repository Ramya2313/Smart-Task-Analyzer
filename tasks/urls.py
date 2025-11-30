# tasks/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, TaskAnalyzerViewSet, frontend_view

router = DefaultRouter()
# Endpoint for CRUD operations: /api/tasks/
router.register(r'tasks', TaskViewSet) 
# Endpoint for scoring: /api/analyzer/score/
router.register(r'analyzer', TaskAnalyzerViewSet, basename='analyzer') 

urlpatterns = [
    # API Endpoints
    path('', include(router.urls)),
    
    # Frontend Endpoint (Serving the index.html from BASE_DIR/frontend)
    # NOTE: You'll need to configure this path in your main backend/urls.py
    # path('', frontend_view, name='frontend'),
]