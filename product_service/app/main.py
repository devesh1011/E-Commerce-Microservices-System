from fastapi import FastAPI
from contextlib import asynccontextmanager
from dotenv import load_dotenv

# from .routers import router
from . import models, database

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    models.Base.metadata.create_all(bind=database.engine)
    yield


app = FastAPI(lifespan=lifespan)

# app.include_router(router, prefix="/products", tags=["products"])


@app.get("/")
def read_root():
    return {"message": "Product service is running"}


@app.get("/test")
def test_endpoint():
    return {"test": "working"}


@app.post("/products/")
def create_product():
    return {"message": "Product created"}


@app.get("/test")
def test_endpoint():
    return {"test": "working"}
