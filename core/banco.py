from peewee import SqliteDatabase

from core.definitions import ARQUIVO_BANCO

banco_peewee = SqliteDatabase(
    str(ARQUIVO_BANCO), pragmas={"foreign_keys": 1}, timeout=30
)
