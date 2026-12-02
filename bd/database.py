import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# En Render se configura DATABASE_URL con la URL de Render PostgreSQL.
# Si no existe, se usa SQLite para desarrollo local.
database_url = os.getenv("DATABASE_URL")

if database_url:
    # Render puede proporcionar URLs con el esquema postgres:// o postgresql://.
    if database_url.startswith("postgres://"):
        database_url = database_url.replace(
            "postgres://", "postgresql+psycopg://", 1
        )
    elif database_url.startswith("postgresql://"):
        database_url = database_url.replace(
            "postgresql://", "postgresql+psycopg://", 1
        )
else:
    # Mantiene la base SQLite que usa este proyecto localmente.
    sqlite_path = Path(__file__).resolve().parent / "movies. sqlite"
    database_url = f"sqlite:///{sqlite_path.as_posix()}"

engine = create_engine(
    database_url,
    echo=os.getenv("SQL_ECHO", "false").lower() == "true",
    pool_pre_ping=True,
)
Session = sessionmaker(bind=engine)
Base = declarative_base()
