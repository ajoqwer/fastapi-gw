from fastapi import FastAPI
from config import APP_NAME
from db.database import init_db, SessionLocal
from db.action import create_demo_users
from route.action import router as api_router
from contextlib import asynccontextmanager

app = FastAPI(title=APP_NAME)


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up...")
    init_db()
    db = SessionLocal()
    create_demo_users(db)
    db.close()
    yield
    print("Shutting down...")


app.include_router(api_router)


@app.get("/")
def read_root():
    return {"status": "ok", "app": APP_NAME}