"""Calcola e salva l'embedding degli articoli della knowledge base che non ne hanno ancora uno.

Si lancia dalla radice del progetto: uv run python -m scripts.index_kb
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import embed_texts
from app.models import KbArticle

with Session(engine) as session:
    # Solo gli articoli senza embedding: rilanciato, lo script non rifà il lavoro già fatto
    query = select(KbArticle).where(KbArticle.embedding.is_(None)).order_by(KbArticle.article_id)
    articles = session.scalars(query).all()

    if not articles:
        print("Niente da indicizzare: tutti gli articoli hanno già un embedding.")
    else:
        texts = [f"{article.title}\n\n{article.content}" for article in articles]
        vectors, cost = embed_texts(texts)

        # Gli articoli sono già nella Session: cambiare un attributo basta, il commit scrive gli UPDATE
        for article, vector in zip(articles, vectors):
            article.embedding = vector
        session.commit()
        print(f"Indicizzati {len(articles)} articoli, costo {cost:.6f} $")
