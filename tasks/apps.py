# tasks/apps.py

from django.apps import AppConfig

class TasksConfig(AppConfig):
    # The default_auto_field defines the type of primary key for models created 
    # when running 'startapp' in recent Django versions.
    default_auto_field = 'django.db.models.BigAutoField'
    
    # The name of the application directory (must match the folder name)
    name = 'tasks'
    
    # A verbose, human-readable name for the application (optional)
    verbose_name = 'Task Analyzer'