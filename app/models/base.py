"""Classe Base dei model ORM legata allo schema configurato."""
from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase

from app.database import settings


class Base(DeclarativeBase):
    metadata = MetaData(schema=settings.db_schema)
