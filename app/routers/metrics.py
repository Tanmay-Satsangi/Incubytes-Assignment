from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Employee
from app.schemas import CountrySalaryMetrics, JobTitleSalaryMetrics

router = APIRouter(prefix="/metrics/salaries", tags=["metrics"])


@router.get("/country/{country}", response_model=CountrySalaryMetrics)
def salary_metrics_by_country(country: str, db: Session = Depends(get_db)):
    key = country.strip().casefold()
    stmt = select(
        func.count(Employee.id),
        func.min(Employee.salary),
        func.max(Employee.salary),
        func.avg(Employee.salary),
    ).where(func.lower(Employee.country) == key)
    row = db.execute(stmt).one()
    count, min_sal, max_sal, avg_sal = int(row[0]), row[1], row[2], row[3]
    label = country.strip()
    if count == 0:
        return CountrySalaryMetrics(
            country=label,
            count=0,
            min_salary=None,
            max_salary=None,
            average_salary=None,
        )
    return CountrySalaryMetrics(
        country=label,
        count=count,
        min_salary=float(min_sal),
        max_salary=float(max_sal),
        average_salary=float(avg_sal),
    )


@router.get("/job-title", response_model=JobTitleSalaryMetrics)
def salary_metrics_by_job_title(
    title: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    key = title.strip().casefold()
    stmt = select(
        func.count(Employee.id),
        func.avg(Employee.salary),
    ).where(func.lower(Employee.job_title) == key)
    row = db.execute(stmt).one()
    count, avg_sal = int(row[0]), row[1]
    label = title.strip()
    if count == 0:
        return JobTitleSalaryMetrics(job_title=label, count=0, average_salary=None)
    return JobTitleSalaryMetrics(job_title=label, count=count, average_salary=float(avg_sal))
