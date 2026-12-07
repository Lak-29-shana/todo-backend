
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.modules.todos import service
from app.modules.todos.models import TodoStatus, TodoPriority
from app.modules.todos.schemas import (
    TodoCreate,
    TodoUpdate,
    TodoResponse,
    TodoListResponse,
    TodoDeleteResponse
)


# Create database session
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# Create router
router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)


# 1. Create a new Todo
@router.post(
    "/",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED
)
def create_todo(
    todo_data: TodoCreate,
    db: Session = Depends(get_db)
):
    return service.create_todo_service(db, todo_data)


# 2. Get all Todos with filtering, search, and pagination
@router.get(
    "/",
    response_model=TodoListResponse
)
def get_all_todos(
    status_filter: TodoStatus | None = Query(default=None, alias="status"),
    priority_filter: TodoPriority | None = Query(default=None, alias="priority"),
    search: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return service.get_all_todos_service(
        db=db,
        status_filter=status_filter,
        priority_filter=priority_filter,
        search=search,
        page=page,
        limit=limit
    )


# 3. Get a Todo by ID
@router.get(
    "/{todo_id}",
    response_model=TodoResponse
)
def get_todo_by_id(
    todo_id: UUID,
    db: Session = Depends(get_db)
):
    return service.get_todo_by_id_service(db, todo_id)


# 4. Update an existing Todo
@router.put(
    "/{todo_id}",
    response_model=TodoResponse
)
def update_todo(
    todo_id: UUID,
    todo_data: TodoUpdate,
    db: Session = Depends(get_db)
):
    return service.update_todo_service(
        db,
        todo_id,
        todo_data
    )


# 5. Delete a Todo
@router.delete(
    "/{todo_id}",
    response_model=TodoDeleteResponse
)
def delete_todo(
    todo_id: UUID,
    db: Session = Depends(get_db)
):
    return service.delete_todo_service(db, todo_id)


# 6. Mark a Todo as completed
@router.patch(
    "/{todo_id}/complete",
    response_model=TodoResponse
)
def mark_todo_completed(
    todo_id: UUID,
    db: Session = Depends(get_db)
):
    return service.mark_todo_completed_service(db, todo_id)


# 7. Mark a Todo as incomplete
@router.patch(
    "/{todo_id}/incomplete",
    response_model=TodoResponse
)
def mark_todo_incomplete(
    todo_id: UUID,
    db: Session = Depends(get_db)
):
    return service.mark_todo_incomplete_service(db, todo_id)
