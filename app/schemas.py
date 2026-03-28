from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class EmployeeBase(BaseModel):
    full_name: str = Field(..., min_length=1)
    job_title: str = Field(..., min_length=1)
    country: str = Field(..., min_length=1)
    salary: float = Field(..., gt=0)


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeRead(EmployeeBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class SalaryCalculationRead(BaseModel):
    employee_id: int
    country: str
    gross_salary: float
    tds_rate: float
    tds_amount: float
    net_salary: float


class CountrySalaryMetrics(BaseModel):
    country: str
    count: int
    min_salary: Optional[float] = None
    max_salary: Optional[float] = None
    average_salary: Optional[float] = None


class JobTitleSalaryMetrics(BaseModel):
    job_title: str
    count: int
    average_salary: Optional[float] = None
