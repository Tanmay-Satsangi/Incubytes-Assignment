from dataclasses import dataclass


@dataclass(frozen=True)
class SalaryBreakdown:
    gross_salary: float
    tds_rate: float
    tds_amount: float
    net_salary: float


def tds_rate_for_country(country: str) -> float:
    normalized = country.strip().casefold()
    if normalized == "india":
        return 0.10
    if normalized == "united states":
        return 0.12
    return 0.0


def compute_salary_breakdown(*, country: str, gross_salary: float) -> SalaryBreakdown:
    rate = tds_rate_for_country(country)
    tds_amount = gross_salary * rate
    net_salary = gross_salary - tds_amount
    return SalaryBreakdown(
        gross_salary=gross_salary,
        tds_rate=rate,
        tds_amount=tds_amount,
        net_salary=net_salary,
    )
