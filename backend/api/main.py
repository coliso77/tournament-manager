from fastapi import FastAPI

fastapi_app = FastAPI()

@fastapi_app.get("/api/health")
def health():
    return {"status", "ok"}