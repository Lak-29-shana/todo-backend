
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from uuid import UUID

from app.modules.todos.models import Todo, TodoStatus, TodoPriority
from app.modules.todos.schemas import TodoCreate, TodoUpdate


def create_todo(db: Session, todo_data: TodoCreate):
    try:
        new_todo = Todo(
    title=todo_data.title,
    description=todo_data.description,
    priority=todo_data.priority,
    due_date=todo_data.due_date
)

        db.add(new_todo)
        db.commit()
        db.refresh(new_todo)

        return new_todo

    except Exception:
        db.rollback()
        raise


def get_todo_by_id(db: Session, todo_id: UUID):
    todo = db.get(Todo, todo_id)
    return todo


def get_all_todos(
    db: Session,
    status_filter: TodoStatus | None = None,
    priority_filter: TodoPriority | None = None,
    search: str | None = None,
    page: int = 1,
    limit: int = 20
):
    # Build the query
    statement = select(Todo)

    # Apply status filter
    if status_filter is not None:
        statement = statement.where(
            Todo.status == status_filter
        )

    # Apply priority filter
    if priority_filter is not None:
        statement = statement.where(
            Todo.priority == priority_filter
        )

    # Apply title search
    if search:
        statement = statement.where(
            Todo.title.ilike(f"%{search}%")
        )

    # Count matching records before pagination
    count_statement = select(func.count()).select_from(
        statement.subquery()
    )
    total = db.scalar(count_statement)

    # Calculate how many records to skip
    offset = (page - 1) * limit

    # Apply pagination
    paginated_statement = statement.offset(offset).limit(limit)

    todos = db.scalars(paginated_statement).all()

    return {
        "items": todos,
        "total": total,
        "page": page,
        "limit": limit
    }


def update_todo(db: Session, todo: Todo, todo_data: TodoUpdate):
    try:
        update_data = todo_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(todo, key, value)

        db.commit()
        db.refresh(todo)

        return todo

    except Exception:
        db.rollback()
        raise


def delete_todo(db: Session, todo: Todo):
    try:
        db.delete(todo)
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise


def mark_todo_completed(db: Session, todo: Todo):
    try:
        todo.status = TodoStatus.COMPLETED

        db.commit()
        db.refresh(todo)

        return todo

    except Exception:
        db.rollback()
        raise


def mark_todo_incomplete(db: Session, todo: Todo):
    try:
        todo.status = TodoStatus.PENDING

        db.commit()
        db.refresh(todo)

        return todo

    except Exception:
        db.rollback()
        raise
