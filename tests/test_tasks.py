def test_create_and_list_tasks(client):
    response = client.post("/tasks", json={"title": "Купить молоко"})
    assert response.status_code == 201
    created = response.json()
    assert created["title"] == "Купить молоко"
    assert created["completed"] is False

    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == [created]


def test_update_task(client):
    task = client.post("/tasks", json={"title": "Старое"}).json()

    response = client.patch(
        f"/tasks/{task['id']}", json={"title": "Новое", "completed": True}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Новое"
    assert response.json()["completed"] is True


def test_partial_update_keeps_other_fields(client):
    task = client.post("/tasks", json={"title": "Задача"}).json()

    response = client.patch(f"/tasks/{task['id']}", json={"completed": True})
    assert response.status_code == 200
    assert response.json()["title"] == "Задача"


def test_delete_task(client):
    task = client.post("/tasks", json={"title": "Удалить"}).json()

    assert client.delete(f"/tasks/{task['id']}").status_code == 204
    assert client.get("/tasks").json() == []


def test_update_missing_task_returns_404(client):
    response = client.patch("/tasks/missing-id", json={"completed": True})
    assert response.status_code == 404


def test_delete_missing_task_returns_404(client):
    assert client.delete("/tasks/missing-id").status_code == 404


def test_empty_title_is_rejected(client):
    assert client.post("/tasks", json={"title": ""}).status_code == 422


def test_too_long_title_is_rejected(client):
    assert client.post("/tasks", json={"title": "a" * 256}).status_code == 422
