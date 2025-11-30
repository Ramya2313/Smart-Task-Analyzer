# tasks/tests.py

from django.test import TestCase
from .models import Task
from .scoring import calculate_task_score
from rest_framework.test import APIClient

class TaskModelTest(TestCase):
    """Tests for the Task model structure and creation."""
    
    def test_task_creation(self):
        """Ensure the Task model can be created and __str__ works."""
        task = Task.objects.create(
            title="Design Frontend Layout",
            description="Create wireframes and basic styling for the dashboard.",
            priority=2,
            estimated_time=4.5
        )
        self.assertEqual(task.title, "Design Frontend Layout")
        self.assertEqual(task.priority, 2)
        self.assertAlmostEqual(task.estimated_time, 4.5)
        self.assertEqual(str(task), "Design Frontend Layout")

class ScoringAlgorithmTest(TestCase):
    """Tests for the custom logic in scoring.py."""
    
    def setUp(self):
        # Create a high-priority, long task
        self.high_task = Task.objects.create(
            title="Critical Server Patch", 
            description="Apply security patch and monitor stability for 8 hours.", 
            priority=3, 
            estimated_time=8.0
        )
        # Create a low-priority, short task with a short description
        self.low_task = Task.objects.create(
            title="Update Documentation", 
            description="Minor typo fixes.", 
            priority=1, 
            estimated_time=0.5
        )
        # Create a medium task with a very long description (300 characters)
        long_desc = "A" * 300
        self.medium_task = Task.objects.create(
            title="Complex Feature Refactor", 
            description=long_desc, 
            priority=2, 
            estimated_time=6.0
        )

    def test_high_priority_scoring(self):
        """Test score calculation for a high-priority task."""
        # Expected Score: (Priority * 10) + (Time / 2) + (Desc Length / 100)
        # (3 * 10) + (8.0 / 2) + (58 / 100) 
        # = 30 + 4.0 + 0.58 = 34.58
        score = calculate_task_score(self.high_task)
        self.assertAlmostEqual(score, 34.58, places=2)

    def test_low_priority_scoring(self):
        """Test score calculation for a low-priority task."""
        # Expected Score: (1 * 10) + (0.5 / 2) + (19 / 100) 
        # = 10 + 0.25 + 0.19 = 10.44
        score = calculate_task_score(self.low_task)
        self.assertAlmostEqual(score, 10.44, places=2)

    def test_description_length_impact(self):
        """Test score calculation with a long description."""
        # Expected Score: (2 * 10) + (6.0 / 2) + (300 / 100) 
        # = 20 + 3.0 + 3.0 = 26.00
        score = calculate_task_score(self.medium_task)
        self.assertAlmostEqual(score, 26.00, places=2)

class TaskAPITest(TestCase):
    """Tests for the API endpoint defined in views.py."""

    def setUp(self):
        self.client = APIClient()
        Task.objects.create(title="T1", priority=3, estimated_time=2.0)
        Task.objects.create(title="T2", priority=1, estimated_time=10.0)
    
    def test_score_endpoint_success(self):
        """Ensure the /api/tasks/score/ endpoint returns a 200 OK and data."""
        response = self.client.get('/api/tasks/score/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)
        
        # Check if the calculated score field is present
        self.assertIn('score', response.data[0])
        self.assertIn('title', response.data[1])