from datetime import datetime

from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    Text,
    DateTime,
)
from sqlalchemy.sql import insert

# SQLite DB file in project root
engine = create_engine("sqlite:///data.db", echo=False, future=True)
metadata = MetaData()

plans_table = Table(
    "plans",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("programme", String(255), nullable=False),
    Column("workload", String(255), nullable=False),
    Column("mood", String(255)),
    Column("plan", Text, nullable=False),
    Column("created_at", DateTime, default=datetime.utcnow),
)

# This will create the table if it doesn't exist already.
metadata.create_all(engine)


def save_plan_sqlite(programme: str, workload: str, mood: str | None, plan: str):
    """
    Persist a generated plan into SQLite.
    """
    with engine.begin() as conn:
        stmt = insert(plans_table).values(
            programme=programme,
            workload=workload,
            mood=mood or "",
            plan=plan,
            created_at=datetime.utcnow(),
        )
        conn.execute(stmt)
