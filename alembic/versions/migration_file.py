from alembic import op
import sqlalchemy as sa


# Migration identification
revision = "a1b2c3d4e5f6"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "todos",

        sa.Column(
            "id",
            sa.Uuid(),
            primary_key=True,
            nullable=False
        ),

        sa.Column(
            "title",
            sa.String(length=255),
            nullable=False
        ),

        sa.Column(
            "description",
            sa.Text(),
            nullable=True
        ),

        sa.Column(
            "status",
            sa.Enum(
                "pending",
                "completed",
                name="todo_status"
            ),
            nullable=False
        ),

        sa.Column(
            "priority",
            sa.Enum(
                "low",
                "medium",
                "high",
                name="todo_priority"
            ),
            nullable=False
        ),

        sa.Column(
            "due_date",
            sa.DateTime(),
            nullable=True
        ),

        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False
        ),

        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False
        )
    )


def downgrade():
    op.drop_table("todos")