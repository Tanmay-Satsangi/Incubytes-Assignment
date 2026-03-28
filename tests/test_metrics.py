from urllib.parse import quote


def _post(client, **kwargs):
    defaults = {
        "full_name": "X",
        "job_title": "Engineer",
        "country": "India",
        "salary": 50_000,
    }
    defaults.update(kwargs)
    return client.post("/employees", json=defaults)


def test_metrics_by_country_min_max_average(client):
    _post(client, country="India", salary=30_000)
    _post(client, country="india", salary=60_000)
    _post(client, country="INDIA", salary=90_000)
    _post(client, country="United States", salary=1_000_000)
    path = f"/metrics/salaries/country/{quote('India')}"
    response = client.get(path)
    assert response.status_code == 200
    body = response.json()
    assert body["country"] == "India"
    assert body["count"] == 3
    assert body["min_salary"] == 30_000
    assert body["max_salary"] == 90_000
    assert body["average_salary"] == 60_000


def test_metrics_by_country_empty(client):
    response = client.get(f"/metrics/salaries/country/{quote('Brazil')}")
    assert response.status_code == 200
    assert response.json() == {
        "country": "Brazil",
        "count": 0,
        "min_salary": None,
        "max_salary": None,
        "average_salary": None,
    }


def test_metrics_by_job_title_average(client):
    _post(client, job_title="Engineer", salary=40_000)
    _post(client, job_title="engineer", salary=60_000)
    _post(client, job_title="Manager", salary=200_000)
    response = client.get("/metrics/salaries/job-title", params={"title": "Engineer"})
    assert response.status_code == 200
    body = response.json()
    assert body["job_title"] == "Engineer"
    assert body["count"] == 2
    assert body["average_salary"] == 50_000


def test_metrics_by_job_title_no_matches(client):
    response = client.get("/metrics/salaries/job-title", params={"title": "Data Scientist"})
    assert response.status_code == 200
    assert response.json() == {
        "job_title": "Data Scientist",
        "count": 0,
        "average_salary": None,
    }


def test_metrics_job_title_requires_query(client):
    response = client.get("/metrics/salaries/job-title")
    assert response.status_code == 422
