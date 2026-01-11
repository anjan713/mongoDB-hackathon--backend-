from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import connect_to_mongo, close_mongo_connection, get_database
from app.routes import router as api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    connect_to_mongo()
    yield
    # Shutdown
    close_mongo_connection()

app = FastAPI(lifespan=lifespan)
app.include_router(api_router)


@app.get("/")
def read_root():
    db = get_database()
    if db is not None:
        return {"message": "Welcome to FastAPI with MongoDB!", "status": "Connected to MongoDB"}
    else:
        return {"message": "Welcome to FastAPI with MongoDB!", "status": "Not connected to MongoDB"}

@app.get("/health")
def health_check():
    db = get_database()
    if db is not None:
        return {"status": "ok", "database": "connected"}
    return {"status": "error", "database": "disconnected"}
