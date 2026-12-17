"""Spezza gli articoli della knowledge base in chunk per sezioni, calcola gli embedding e li salva in kb_chunk.

Salta gli articoli che hanno già dei chunk, quindi rilanciato non rifà il lavoro già fatto.
Si lancia dalla radice del progetto: uv run python -m scripts.index_chunks
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import embed_texts
from app.models import KbChunk
from app.rag import build_chunks, chunk_embedding_text, load_articles

with Session(engine) as session:
    # Gli articoli che hanno già dei chunk si saltano
    done = set(session.scalars(select(KbChunk.article_id)))
    articles = [article for article in load_articles() if article.article_id not in done]

    if not articles:
        print("Niente da indicizzare: tutti gli articoli hanno già i loro chunk.")
    else:
        chunks = [chunk for article in articles for chunk in build_chunks(article)]
        vectors, cost = embed_texts([chunk_embedding_text(chunk) for chunk in chunks])

        for chunk, vector in zip(chunks, vectors):
            session.add(KbChunk(**chunk, embedding=vector))
        session.commit()
        print(f"Indicizzati {len(chunks)} chunk da {len(articles)} articoli, costo {cost:.6f} $")
