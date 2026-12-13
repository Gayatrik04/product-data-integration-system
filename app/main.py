
from fastapi import FastAPI

from app.routes.books import router as books_router
from app.routes.logs import router as logs_router

app = FastAPI(
    title="Product Data Integration System",
    description="API for managing and integrating book data",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Product Data Integration System is running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(books_router)
app.include_router(logs_router)
