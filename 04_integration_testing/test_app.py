import json
import sqlite3

import pytest

from app import create_app, export_tasks


@pytest.fixture
def resources(tmp_path):
    db_path = tmp_path / "tasks.db"
    export_path = tmp_path / "tasks.json"
    app = create_app(db_path, export_path)
    return app.test_client(), db_path, export_path


def test_create_task(resources):
    client, db_path, export_path = resources

    response = client.post("/tasks", json={"title": "Вивчити pytest"})

    assert response.status_code == 201
    assert response.get_json()["title"] == "Вивчити pytest"
    with sqlite3.connect(db_path) as connection:
        row = connection.execute("SELECT title FROM tasks").fetchone()
    assert row == ("Вивчити pytest",)
    assert json.loads(export_path.read_text(encoding="utf-8"))[0]["title"] == "Вивчити pytest"


def test_get_tasks(resources):
    client, _, _ = resources
    client.post("/tasks", json={"title": "Перше завдання"})
    client.post("/tasks", json={"title": "Друге завдання"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert [task["title"] for task in response.get_json()] == [
        "Перше завдання",
        "Друге завдання",
    ]


def test_create_task_requires_title(resources):
    client, _, export_path = resources

    response = client.post("/tasks", json={})

    assert response.status_code == 400
    assert not export_path.exists()


def test_export_empty_list(resources):
    client, db_path, export_path = resources

    export_tasks(db_path, export_path)

    assert client.get("/tasks").get_json() == []
    assert json.loads(export_path.read_text(encoding="utf-8")) == []


def test_corrupted_json_is_overwritten(resources):
    client, _, export_path = resources
    export_path.write_text("{пошкоджено", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        json.loads(export_path.read_text(encoding="utf-8"))

    response = client.post("/tasks", json={"title": "Нове"})

    assert response.status_code == 201
    assert json.loads(export_path.read_text(encoding="utf-8")) == [
        {"id": 1, "title": "Нове"}
    ]


def test_two_tasks_order_in_database(resources):
    client, db_path, _ = resources

    client.post("/tasks", json={"title": "Перше"})
    client.post("/tasks", json={"title": "Друге"})

    with sqlite3.connect(db_path) as connection:
        rows = connection.execute("SELECT id, title FROM tasks ORDER BY id").fetchall()
    assert rows == [(1, "Перше"), (2, "Друге")]


def test_delete_task(resources):
    client, db_path, export_path = resources
    client.post("/tasks", json={"title": "Видалити"})
    client.post("/tasks", json={"title": "Залишити"})

    response = client.delete("/tasks/1")

    assert response.status_code == 204
    with sqlite3.connect(db_path) as connection:
        rows = connection.execute("SELECT id, title FROM tasks").fetchall()
    assert rows == [(2, "Залишити")]
    assert json.loads(export_path.read_text(encoding="utf-8")) == [
        {"id": 2, "title": "Залишити"}
    ]


def test_delete_missing_task(resources):
    client, _, export_path = resources

    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert not export_path.exists()
