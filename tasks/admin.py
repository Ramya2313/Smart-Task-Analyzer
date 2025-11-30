# tasks/admin.py

from django.contrib import admin
from .models import Task

# Option 1: Simple registration
# admin.site.register(Task) 

# Option 2: Registration with customization (recommended)
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # Fields displayed in the list view of the admin site
    list_display = ('title', 'priority', 'estimated_time', 'id')
    
    # Fields that can be used for searching in the admin site
    search_fields = ('title', 'description')
    
    # Fields that can be filtered on in the admin site sidebar
    list_filter = ('priority',)
    
    # Fields to display in the form view, in a specific order
    fieldsets = (
        (None, {
            'fields': ('title', 'description')
        }),
        ('Analysis Details', {
            'fields': ('priority', 'estimated_time'),
            'classes': ('collapse',), # Optional: Collapse this section by default
        }),
    )