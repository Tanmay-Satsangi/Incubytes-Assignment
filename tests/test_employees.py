def _sample_payload(**overrides):
    base = {
        "full_name": "Ada Lovelace",
        "job_title": "Engineer",
        "country": "United Kingdom",
        "salary": 100_000.00,
    }
    base.update(overrides)
    return base


def test_create_employee(client):
    payload = _sample_payload()
    response = client.post("/employees", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["full_name"] == payload["full_name"]
    assert body["job_title"] == payload["job_title"]
    assert body["country"] == payload["country"]
    assert float(body["salary"]) == payload["salary"]


def test_get_employee_by_id(client):
    created = client.post("/employees", json=_sample_payload()).json()
    response = client.get(f"/employees/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_get_employee_not_found(client):
    response = client.get("/employees/999")
    assert response.status_code == 404


def test_list_employees(client):
    assert client.get("/employees").json() == []
    a = client.post("/employees", json=_sample_payload(full_name="A")).json()
    b = client.post("/employees", json=_sample_payload(full_name="B", salary=50_000)).json()
    response = client.get("/employees")
    assert response.status_code == 200
    assert response.json() == [a, b]


def test_update_employee(client):
    created = client.post("/employees", json=_sample_payload()).json()
    updated_body = _sample_payload(full_name="Augusta Ada King", salary=120_000)
    response = client.put(f"/employees/{created['id']}", json=updated_body)
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == created["id"]
    assert body["full_name"] == "Augusta Ada King"
    assert float(body["salary"]) == 120_000


def test_update_employee_not_found(client):
    response = client.put("/employees/42", json=_sample_payload())
    assert response.status_code == 404


def test_delete_employee(client):
    created = client.post("/employees", json=_sample_payload()).json()
    assert client.delete(f"/employees/{created['id']}").status_code == 204
    assert client.get(f"/employees/{created['id']}").status_code == 404


def test_delete_employee_not_found(client):
    assert client.delete("/employees/99").status_code == 404


def test_create_employee_rejects_non_positive_salary(client):
    payload = _sample_payload(salary=0)
    assert client.post("/employees", json=payload).status_code == 422
