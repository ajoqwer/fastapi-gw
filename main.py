from fastapi import FastAPI
from config import APP_NAME, PORT
from db.database import init_db, SessionLocal
from db.action import create_demo_users
from route.action import router as api_router
from contextlib import asynccontextmanager
import uvicorn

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


# Add a run entrypoint so this file can start the server with a configured port
if __name__ == "__main__":
    

    uvicorn.run("main:app", host="0.0.0.0", port=int(PORT), reload=True)
