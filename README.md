# Salary Management API

REST API for **employee CRUD**, **salary calculation** (country-based TDS), and **salary metrics** (by country and job title). Data is stored in **SQLite** via SQLAlchemy.

## Requirements

- Python 3.9+

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- OpenAPI docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

The SQLite file is created at `./salary_management.db` on startup.

## Tests (TDD)

```bash
pytest
```

Tests use an in-memory SQLite database and FastAPI dependency overrides; they do not touch the on-disk database file.

## API overview

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health` | Liveness check |
| `GET` | `/employees` | List employees (ordered by id) |
| `POST` | `/employees` | Create employee |
| `GET` | `/employees/{id}` | Get employee by id |
| `PUT` | `/employees/{id}` | Replace employee |
| `DELETE` | `/employees/{id}` | Delete employee |
| `GET` | `/employees/{id}/salary-calculation` | Gross, TDS rate/amount, net (from stored salary) |
| `GET` | `/metrics/salaries/country/{country}` | Min, max, average salary for a country (case-insensitive match) |
| `GET` | `/metrics/salaries/job-title?title=...` | Average salary for a job title (case-insensitive match) |

### Employee fields

- `full_name`, `job_title`, `country` (non-empty strings)
- `salary` (number, must be greater than 0)

### Deduction rules (TDS on gross)

- **India**: 10%
- **United States**: 12%
- **All other countries**: no deduction (net = gross)

Country matching for TDS uses the stored `country` string, compared case-insensitively after trim, to `India` and `United States`.

### Metrics edge cases

- If no employees match the country: `count: 0`, `min_salary` / `max_salary` / `average_salary` are `null`.
- If no employees match the job title: `count: 0`, `average_salary` is `null`.
- `GET /metrics/salaries/job-title` without `title` returns `422`.

## Implementation details

### TDD and git history

Development followed **Test-Driven Development**: failing tests were committed first, then the smallest implementation to pass, with occasional follow-up tests for extra coverage. Commit messages are labeled **(red)** / **(green)** where that cycle is explicit. Please inspect `git log` for the full sequence.

### Use of AI

- **Tooling**: [Cursor](https://cursor.com) (agent chat) was used to scaffold the project layout, draft pytest cases, implement FastAPI routes and SQLAlchemy models, and iterate until tests passed.
- **Prompts / workflow**: The assignment brief was pasted as the primary spec; follow-up prompts asked for strict TDD-style commits, SQLite persistence, and the exact deduction and metrics rules. AI suggestions were reviewed and adjusted (for example route shapes, response bodies for empty metrics, and case-insensitive matching).
- **Rationale**: AI accelerated boilerplate and test listing; human review focused on API contracts, edge cases, and keeping the codebase small and production-shaped (validation, clear modules, deterministic fast tests).

**Submission**: Use the **GitHub Classroom repository** you were given for the official hand-in; copy or push this work there as required by Incubyte’s process.
