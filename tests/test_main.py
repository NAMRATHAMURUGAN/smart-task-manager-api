import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# ---------- Helper Function ----------

def get_token():

    # Register (ignore if already exists)
    client.post(
        "/register",
        json={
            "username": "pytestuser",
            "password": "123456"
        }
    )

    # Login
    response = client.post(
        "/login",
        data={
            "username": "pytestuser",
            "password": "123456"
        }
    )

    token = response.json()["access_token"]

    return token


# ---------- Test Create Task ----------

def test_create_task():

    token = get_token()

    response = client.post(
        "/tasks",
        json={
            "task": "Finish Internship ASAP"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Task Added"


# ---------- Test Get Tasks ----------

def test_get_tasks():

    token = get_token()

    response = client.get(
        "/tasks",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# ---------- Test Delete Task ----------

def test_delete_task():

    token = get_token()

    create = client.post(
        "/tasks",
        json={
            "task": "Delete Me"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    tasks = client.get(
        "/tasks",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    task_id = tasks.json()[-1]["id"]

    delete = client.delete(
        f"/tasks/{task_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert delete.status_code == 200
    assert delete.json()["message"] == "Task Deleted"