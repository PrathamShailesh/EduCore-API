"""initial schema

Revision ID: 0001_initial
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    role = sa.Enum("ADMIN", "TEACHER", "PARENT", name="role")
    session_status = sa.Enum("SCHEDULED", "COMPLETED", "CANCELLED", name="sessionstatus")
    evaluation_status = sa.Enum("QUEUED", "PROCESSING", "COMPLETED", "FAILED", name="evaluationstatus")
    op.create_table("users", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("name", sa.String(150), nullable=False), sa.Column("email", sa.String(255), nullable=False), sa.Column("password_hash", sa.String(255), nullable=False), sa.Column("role", role, nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()), sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()))
    op.create_index("ix_users_email", "users", ["email"], unique=True)
    op.create_table("sessions", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("title", sa.String(200), nullable=False), sa.Column("description", sa.Text()), sa.Column("teacher_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False), sa.Column("scheduled_at", sa.DateTime(timezone=True), nullable=False), sa.Column("status", session_status, nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))
    op.create_table("evaluations", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("session_id", sa.Integer(), sa.ForeignKey("sessions.id"), nullable=False), sa.Column("status", evaluation_status, nullable=False), sa.Column("result", sa.JSON()), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()), sa.Column("completed_at", sa.DateTime(timezone=True)))

def downgrade():
    op.drop_table("evaluations"); op.drop_table("sessions"); op.drop_index("ix_users_email", table_name="users"); op.drop_table("users")
