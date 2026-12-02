import os

from dotenv import load_dotenv
from peewee import PostgresqlDatabase, SqliteDatabase

from core.definitions import ARQUIVO_BANCO

load_dotenv()

DB_ENGINE = os.getenv("DB_ENGINE", "sqlite")

if DB_ENGINE == "postgres":
    banco_peewee = PostgresqlDatabase(
        os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
    )

elif DB_ENGINE == "sqlite":
    banco_peewee = SqliteDatabase(
        str(ARQUIVO_BANCO), pragmas={"foreign_keys": 1}, timeout=30
    )

else:
    raise ValueError(f"SGBD não suportado: {DB_ENGINE}")
