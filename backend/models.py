import sqlalchemy
from backend.database import metadata

# Users table — one row per registered tenant
users = sqlalchemy.Table(
    "users",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True, autoincrement=True),
    sqlalchemy.Column("username", sqlalchemy.String, unique=True, nullable=False),
    sqlalchemy.Column("email", sqlalchemy.String, unique=True, nullable=False),
    sqlalchemy.Column("hashed_password", sqlalchemy.String, nullable=False),
    # Each user gets a unique tenant_id to namespace their ChromaDB collection
    sqlalchemy.Column("tenant_id", sqlalchemy.String, unique=True, nullable=False),
)
