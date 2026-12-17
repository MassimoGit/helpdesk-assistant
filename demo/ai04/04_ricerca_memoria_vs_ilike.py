"""Confronta ricerca semantica in memoria (top-k) e ILIKE su sinonimi e codici di errore.

Si lancia dalla radice del progetto: uv run python -m demo.ai04.04_ricerca_memoria_vs_ilike
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import embed_texts
from app.models import KbArticle
from scripts.embeddings_basics import cosine_distance

with Session(engine) as session:
    articles = session.scalars(select(KbArticle).order_by(KbArticle.article_id)).all()

texts = [f"{article.title}\n\n{article.content}" for article in articles]
vectors, cost = embed_texts(texts)
print(f"{len(vectors)} vettori di {len(vectors[0])} numeri, costo {cost:.6f} $")


def search_memory(question, k=3):
    """I k articoli più vicini alla domanda, con la distanza coseno."""
    query_vectors, _ = embed_texts([question])
    query_vector = query_vectors[0]
    ranked = sorted(zip(articles, vectors), key=lambda pair: cosine_distance(query_vector, pair[1]))
    return [(article, cosine_distance(query_vector, vector)) for article, vector in ranked[:k]]


def search_words(words):
    """Gli articoli il cui contenuto contiene queste parole esatte (ILIKE)."""
    query = select(KbArticle).where(KbArticle.content.ilike(f"%{words}%")).order_by(KbArticle.article_id)
    with Session(engine) as session:
        return session.scalars(query).all()


question = "ho perso il telefono con l'app di autenticazione"
print("\n--- Caso 1: sinonimi ---")
for words in (question, "perso il telefono", "app di autenticazione"):
    print(f"ILIKE '%{words}%':", [article.code for article in search_words(words)])
print("ricerca semantica:", [article.code for article, _ in search_memory(question)])

code = "ERR-VPN-403"
print("\n--- Caso 2: codice esatto ---")
print(f"ILIKE '%{code}%':", [article.code for article in search_words(code)])
print("ricerca semantica:", [article.code for article, _ in search_memory(code)])
