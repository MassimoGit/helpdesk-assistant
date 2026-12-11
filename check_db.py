"""Conta i ticket presenti nello schema helpdesk_ai."""
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Ticket

with Session(engine) as session:
    total = session.scalar(select(func.count()).select_from(Ticket))
    print("search_path:", session.scalar(text("SHOW search_path")))

print("Ticket in totale:", total)
