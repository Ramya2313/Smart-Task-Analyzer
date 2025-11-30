# tasks/scoring.py

from .models import Task

def calculate_task_score(task: Task) -> float:
    """
    Calculates an analysis score for a given task based on Priority, 
    Estimated Time, and Description Length.
    
    Algorithm Components:
    1. Priority Weight: Priority (1-3) * 10 
    2. Time Weight: Estimated_Time * 0.5 (Longer time = more complex)
    3. Detail Weight: Description Length / 100 (More detailed description = more complex)
    """
    
    # 1. Weight based on Priority
    priority_weight = task.priority * 10
    
    # 2. Weight based on Estimated Time
    time_weight = task.estimated_time * 0.5
    
    # 3. Weight based on Description Detail
    description_length = len(task.description) if task.description else 0
    description_weight = description_length / 100

    final_score = priority_weight + time_weight + description_weight
    
    return round(final_score, 2)

def get_tasks_with_scores():
    """Fetches all tasks, calculates their score, and returns a list of dictionaries."""
    tasks = Task.objects.all()
    results = []
    
    for task in tasks:
        score = calculate_task_score(task)
        results.append({
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'priority': task.get_priority_display(), # Use get_FIELD_display() for human-readable choice
            'estimated_time': task.estimated_time,
            'score': score
        })
        
    # Sort the results by the calculated score (highest score first)
    results.sort(key=lambda item: item['score'], reverse=True)
    
    return results