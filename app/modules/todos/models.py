
import uuid
from datetime import datetime, timezone
from enum import Enum

from sqlalchemy import String, Text, DateTime, Enum as SQLAlchemyEnum, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base

class TodoStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"

class TodoPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Todo(Base):
    __tablename__ = "todos"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )
    status: Mapped[TodoStatus] = mapped_column(
        SQLAlchemyEnum(
            TodoStatus,
            values_callable=lambda enum_cls: [item.value for item in enum_cls],
            name="todo_status"
        ),
        default=TodoStatus.PENDING,
        nullable=False
    )
    priority: Mapped[TodoPriority] = mapped_column(
        SQLAlchemyEnum(
            TodoPriority,
            values_callable=lambda enum_cls: [item.value for item in enum_cls],
            name="todo_priority"
        ),
        default=TodoPriority.MEDIUM,
        nullable=False
    )
    due_date: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True 
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        onupdate=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        nullable=False
    )
