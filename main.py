from fastapi import FastAPI
from app.routers import notes

app = FastAPI(title="Notes API")

app.include_router(notes.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Notes API"}
