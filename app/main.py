
from fastapi import FastAPI

from app.modules.todos.controller import router as todos_router


# Create FastAPI application
app = FastAPI(
    title="Todo Management API",
    description="A REST API for managing Todo tasks",
    version="1.0.0"
)


# Register Todo router
app.include_router(todos_router)
