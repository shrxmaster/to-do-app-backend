def test_create_and_list_categories(client):
    response = client.post("/categories", json={"name": "Работа"})
    assert response.status_code == 201
    created = response.json()
    assert created["name"] == "Работа"

    assert client.get("/categories").json() == [created]


def test_update_category(client):
    category = client.post("/categories", json={"name": "Старая"}).json()

    response = client.patch(f"/categories/{category['id']}", json={"name": "Новая"})
    assert response.status_code == 200
    assert response.json()["name"] == "Новая"


def test_delete_category(client):
    category = client.post("/categories", json={"name": "Удалить"}).json()

    assert client.delete(f"/categories/{category['id']}").status_code == 204
    assert client.get("/categories").json() == []


def test_missing_category_returns_404(client):
    assert client.patch("/categories/missing", json={"name": "x"}).status_code == 404
    assert client.delete("/categories/missing").status_code == 404


def test_empty_name_is_rejected(client):
    assert client.post("/categories", json={"name": ""}).status_code == 422
