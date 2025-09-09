from fastapi import FastAPI
from dotenv import load_dotenv
from .routers import router

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Notification Service",
    description="Email notification service for ecommerce platform",
    version="1.0.0",
)

app.include_router(router, prefix="/api/v1", tags=["notifications"])


@app.get("/")
async def root():
    return {"message": "Notification Service is running"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8080)
