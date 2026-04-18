import pytest
from django.urls import reverse

from .models import Task


@pytest.fixture
def task(db):
    return Task.objects.create(title="Test Task", description="A test description")


@pytest.mark.django_db
def test_task_creation():
    task = Task.objects.create(title="Buy milk")
    assert task.title == "Buy milk"
    assert task.is_completed is False
    assert task.created_at is not None


@pytest.mark.django_db
def test_task_list_view(client, task):
    response = client.get(reverse("task-list"))
    assert response.status_code == 200
    assert task.title in response.content.decode()


@pytest.mark.django_db
def test_task_create_view(client):
    response = client.post(reverse("task-create"), {"title": "New Task", "description": ""})
    assert response.status_code == 302
    assert Task.objects.filter(title="New Task").exists()


@pytest.mark.django_db
def test_task_update_view(client, task):
    response = client.post(
        reverse("task-update", args=[task.pk]),
        {"title": "Updated Task", "description": "", "is_completed": False},
    )
    assert response.status_code == 302
    task.refresh_from_db()
    assert task.title == "Updated Task"


@pytest.mark.django_db
def test_task_delete_view(client, task):
    response = client.post(reverse("task-delete", args=[task.pk]))
    assert response.status_code == 302
    assert not Task.objects.filter(pk=task.pk).exists()
