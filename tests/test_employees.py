def test_create_employee(client):
    payload = {
        "full_name": "Ada Lovelace",
        "job_title": "Engineer",
        "country": "United Kingdom",
        "salary": 100_000.00,
    }
    response = client.post("/employees", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["full_name"] == payload["full_name"]
    assert body["job_title"] == payload["job_title"]
    assert body["country"] == payload["country"]
    assert float(body["salary"]) == payload["salary"]
