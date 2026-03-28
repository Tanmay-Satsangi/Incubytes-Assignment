import pytest


@pytest.mark.parametrize(
    ("country", "gross", "expected_tds_rate", "expected_tds", "expected_net"),
    [
        ("India", 100_000, 0.10, 10_000, 90_000),
        ("india", 50_000, 0.10, 5_000, 45_000),
        ("United States", 100_000, 0.12, 12_000, 88_000),
        ("united states", 100_000, 0.12, 12_000, 88_000),
        ("United Kingdom", 80_000, 0.0, 0.0, 80_000),
        ("Germany", 60_000, 0.0, 0.0, 60_000),
    ],
)
def test_tds_rules(country, gross, expected_tds_rate, expected_tds, expected_net):
    from app.services.salary import compute_salary_breakdown

    result = compute_salary_breakdown(country=country, gross_salary=gross)
    assert result.tds_rate == pytest.approx(expected_tds_rate)
    assert result.tds_amount == pytest.approx(expected_tds)
    assert result.net_salary == pytest.approx(expected_net)
    assert result.gross_salary == pytest.approx(gross)


def test_salary_calculation_endpoint_india(client):
    emp = client.post(
        "/employees",
        json={
            "full_name": "Ravi Kumar",
            "job_title": "Developer",
            "country": "India",
            "salary": 200_000,
        },
    ).json()
    response = client.get(f"/employees/{emp['id']}/salary-calculation")
    assert response.status_code == 200
    body = response.json()
    assert body["employee_id"] == emp["id"]
    assert body["gross_salary"] == 200_000
    assert body["tds_rate"] == 0.10
    assert body["tds_amount"] == 20_000
    assert body["net_salary"] == 180_000


def test_salary_calculation_endpoint_not_found(client):
    response = client.get("/employees/404/salary-calculation")
    assert response.status_code == 404


def test_salary_calculation_endpoint_united_states(client):
    emp = client.post(
        "/employees",
        json={
            "full_name": "Jane Doe",
            "job_title": "Analyst",
            "country": "United States",
            "salary": 100_000,
        },
    ).json()
    body = client.get(f"/employees/{emp['id']}/salary-calculation").json()
    assert body["tds_rate"] == 0.12
    assert body["tds_amount"] == 12_000
    assert body["net_salary"] == 88_000
