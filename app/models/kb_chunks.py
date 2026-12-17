"""Model ORM della tabella helpdesk_ai.kb_chunk: un pezzo (chunk) di un articolo della knowledge base."""
from pgvector.sqlalchemy import Vector
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class KbChunk(Base):
    __tablename__ = "kb_chunk"

    chunk_id: Mapped[int] = mapped_column("id_chunk", primary_key=True)
    article_id: Mapped[int] = mapped_column("id_articolo", ForeignKey("kb_articoli.id_articolo"))
    code: Mapped[str] = mapped_column("codice")
    article_title: Mapped[str] = mapped_column("titolo_articolo")
    section_title: Mapped[str] = mapped_column("titolo_sezione")
    position: Mapped[int] = mapped_column("posizione")
    # Categoria e stato sono copiati dall'articolo: servono come filtri nella ricerca
    category: Mapped[str] = mapped_column("categoria")
    status: Mapped[str] = mapped_column("stato")
    text: Mapped[str] = mapped_column("testo")
    # Il vettore del testo del chunk (titolo, sezione e testo), con le stesse 1024 dimensioni di KbArticle
    embedding: Mapped[list[float] | None] = mapped_column(Vector(1024))
