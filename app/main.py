from fastapi import FastAPI

app = FastAPI(title="Salary Management API")


@app.get("/health")
def health():
    return {"status": "ok"}
