# backend/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django Admin Interface
    path('admin/', admin.site.urls),
    
    # API endpoints (All API calls start with /api/)
    path('api/', include('tasks.urls')),
]