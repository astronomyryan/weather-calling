"""create users and sent_alerts tables"""

from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "users",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("phone", sa.String, nullable=False),
        sa.Column("lat", sa.Float, nullable=False),
        sa.Column("lon", sa.Float, nullable=False),
        sa.Column("opt_in", sa.Boolean, nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_users_phone", "users", ["phone"])
    op.create_index("ix_users_opt_in", "users", ["opt_in"])

    op.create_table(
        "sent_alerts",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("alert_id", sa.String, nullable=False),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id"), nullable=False),
        sa.Column("sent_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.UniqueConstraint("alert_id", "user_id", name="uq_alert_user"),
    )
    op.create_index("ix_sent_alerts_alert_id", "sent_alerts", ["alert_id"])


def downgrade():
    op.drop_index("ix_sent_alerts_alert_id", table_name="sent_alerts")
    op.drop_table("sent_alerts")
    op.drop_index("ix_users_opt_in", table_name="users")
    op.drop_index("ix_users_phone", table_name="users")
    op.drop_table("users")
