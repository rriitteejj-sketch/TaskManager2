import pytest
from app import app, tasks


@pytest.fixture
def client():
    app.config["TESTING"] = True
    tasks.clear()

    with app.test_client() as client:
        yield client

    tasks.clear()


def test_home_page(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"TaskManager2" in response.data


def test_add_task(client):
    response = client.post(
        "/add",
        data={"task": "Study DevOps"}
    )

    assert response.status_code == 302
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Study DevOps"


def test_complete_task(client):
    client.post("/add", data={"task": "Study Python"})

    response = client.get("/complete/1")

    assert response.status_code == 302
    assert tasks[0]["completed"] is True


def test_delete_task(client):
    client.post("/add", data={"task": "Study Docker"})

    assert len(tasks) == 1

    response = client.get("/delete/1")

    assert response.status_code == 302
    assert len(tasks) == 0

def test_add_empty_task(client):
    client.post("/add", data={"task": "   "})

    assert len(tasks) == 0
