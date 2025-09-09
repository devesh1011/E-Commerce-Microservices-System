from fastapi import FastAPI
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from .routers import router
from . import models, database

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    models.Base.metadata.create_all(bind=database.engine)
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router, prefix="/api/v1", tags=["orders"])
