
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from uuid import UUID

from app.modules.todos import repository
from app.modules.todos.schemas import TodoCreate, TodoUpdate


# 1. Create a new Todo
def create_todo_service(db: Session, todo_data: TodoCreate):
    new_todo = repository.create_todo(db, todo_data)
    return new_todo


# 2. Get a Todo by ID
def get_todo_by_id_service(db: Session, todo_id: UUID):
    todo = repository.get_todo_by_id(db, todo_id)

    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return todo


# 3. Get all Todos with optional filtering


def get_all_todos_service(
    db: Session,
    status_filter=None,
    priority_filter=None,
    search: str | None = None,
    page: int = 1,
    limit: int = 20
):
    todos = repository.get_all_todos(
        db=db,
        status_filter=status_filter,
        priority_filter=priority_filter,
        search=search,
        page=page,
        limit=limit
    )

    return todos


# 4. Update an existing Todo
def update_todo_service(
    db: Session,
    todo_id: UUID,
    todo_data: TodoUpdate
):
    todo = repository.get_todo_by_id(db, todo_id)

    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    updated_todo = repository.update_todo(
        db,
        todo,
        todo_data
    )

    return updated_todo


# 5. Delete a Todo
def delete_todo_service(db: Session, todo_id: UUID):
    todo = repository.get_todo_by_id(db, todo_id)

    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    repository.delete_todo(db, todo)

    return {"message": "Todo deleted successfully"}


# 6. Mark a Todo as completed
def mark_todo_completed_service(db: Session, todo_id: UUID):
    todo = repository.get_todo_by_id(db, todo_id)

    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    updated_todo = repository.mark_todo_completed(db, todo)

    return updated_todo


# 7. Mark a Todo as incomplete
def mark_todo_incomplete_service(db: Session, todo_id: UUID):
    todo = repository.get_todo_by_id(db, todo_id)

    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    updated_todo = repository.mark_todo_incomplete(db, todo)

    return updated_todo
