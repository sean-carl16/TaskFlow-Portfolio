from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Task


class TaskTests(TestCase):

    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            username="testuser"
        )

        self.other_user = User.objects.create_user(
            username="otheruser"
        )

        self.task = Task.objects.create(
            owner=self.user,
            title="Fix login bug",
            description="Investigate validation",
            priority="High"
        )

        self.other_task = Task.objects.create(
            owner=self.other_user,
            title="Private task",
            priority="Low"
        )

        self.client.force_login(self.user)

    # Test 1: Authentication
    def test_dashboard_requires_login(self):
        self.client.logout()

        response = self.client.get(
            reverse("tasks:dashboard")
        )

        self.assertEqual(response.status_code, 302)

    # Test 2: User-specific dashboard
    def test_dashboard_task_ownership(self):
        response = self.client.get(
            reverse("tasks:dashboard")
        )

        self.assertContains(response, self.task.title)
        self.assertNotContains(response, self.other_task.title)

    # Test 3: Task creation
    def test_create_task(self):
        response = self.client.post(
            reverse("tasks:task_create"),
            {
                "title": "New task",
                "description": "Test description",
                "priority": "Medium"
            }
        )

        self.assertEqual(response.status_code, 302)

        task = Task.objects.get(title="New task")
        self.assertEqual(task.owner, self.user)

    # Test 4: Form validation
    def test_invalid_task_title(self):
        response = self.client.post(
            reverse("tasks:task_create"),
            {
                "title": "AB",
                "priority": "Medium"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            Task.objects.filter(title="AB").exists()
        )

    # Test 5: Task updating
    def test_update_task(self):
        response = self.client.post(
            reverse("tasks:task_update", args=[self.task.id]),
            {
                "title": "Updated task",
                "description": "Updated description",
                "priority": "Medium"
            }
        )

        self.task.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.task.title, "Updated task")

    # Test 6: Completion toggling
    def test_toggle_task(self):
        response = self.client.post(
            reverse("tasks:task_toggle", args=[self.task.id])
        )

        self.task.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertTrue(self.task.completed)

    # Test 7: Task deletion
    def test_delete_task(self):
        response = self.client.post(
            reverse("tasks:task_delete", args=[self.task.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Task.objects.filter(pk=self.task.id).exists()
        )

    # Test 8: Unauthorized task access
    def test_unauthorized_task_access(self):
        response = self.client.get(
            reverse(
                "tasks:task_detail",
                args=[self.other_task.id]
            )
        )

        self.assertEqual(response.status_code, 404)

    # Test 9: Unauthorized deletion
    def test_unauthorized_delete(self):
        response = self.client.post(
            reverse(
                "tasks:task_delete",
                args=[self.other_task.id]
            )
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Task.objects.filter(
                pk=self.other_task.id
            ).exists()
        )

    # Test 10: API authorization
    def test_api_requires_login(self):
        self.client.logout()

        response = self.client.get("/api/tasks/")

        self.assertEqual(response.status_code, 403)

    # Test 11: API task ownership
    def test_api_task_ownership(self):
        response = self.client.get("/api/tasks/")

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["id"], self.task.id)