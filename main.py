from fastapi import FastAPI
from app.routers import notes

app = FastAPI(title="Notes API")

# Router will be included in the next branch (feature-implementation)
# app.include_router(notes.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Notes API"}
