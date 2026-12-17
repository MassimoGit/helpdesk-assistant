"""Model ORM della tabella helpdesk_ai.kb_articoli con colonna embedding pgvector."""
from datetime import date

from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class KbArticle(Base):
    __tablename__ = "kb_articoli"

    article_id: Mapped[int] = mapped_column("id_articolo", primary_key=True)
    code: Mapped[str] = mapped_column("codice")
    title: Mapped[str] = mapped_column("titolo")
    category: Mapped[str] = mapped_column("categoria")
    content: Mapped[str] = mapped_column("contenuto")
    updated_at: Mapped[date] = mapped_column("aggiornato_il")
    # Nel database vale "pubblicato" oppure "archiviato"
    status: Mapped[str] = mapped_column("stato")
    # Il vettore del testo, con tanti numeri quanti ne dà il modello. Vale NULL finché lo script di indicizzazione non lo calcola
    embedding: Mapped[list[float] | None] = mapped_column(Vector(1024))
