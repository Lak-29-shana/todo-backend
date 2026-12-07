
from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

from app.modules.todos.models import TodoStatus, TodoPriority


# Schema for creating a Todo
class TodoCreate(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=255
    )
    description: str | None = None
    priority: TodoPriority = TodoPriority.MEDIUM
    due_date: datetime | None = None


# Schema for updating a Todo
class TodoUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=255
    )
    description: str | None = None
    priority: TodoPriority | None = None
    due_date: datetime | None = None


# Schema for returning a single Todo
class TodoResponse(BaseModel):
    id: UUID
    title: str
    description: str | None
    status: TodoStatus
    priority: TodoPriority
    due_date: datetime | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Schema for returning paginated Todos
class TodoListResponse(BaseModel):
    items: list[TodoResponse]
    total: int
    page: int
    limit: int

class TodoDeleteResponse(BaseModel):
    message: str

