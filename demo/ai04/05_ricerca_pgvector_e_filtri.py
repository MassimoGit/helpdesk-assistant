"""Ricerca su PostgreSQL con cosine_distance (<=>) e filtri SQL (WHERE categoria / stato).

Si lancia dalla radice del progetto: uv run python -m demo.ai04.05_ricerca_pgvector_e_filtri
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import embed_texts
from app.models import KbArticle

question = "ho perso il telefono con l'app di autenticazione"
query_vectors, _ = embed_texts([question])
query_vector = query_vectors[0]

query = select(KbArticle).order_by(KbArticle.embedding.cosine_distance(query_vector)).limit(3)
print("SQL generato:\n", query)

with Session(engine) as session:
    found = session.scalars(query).all()

print("\n--- Top-3 dal database ---")
for article in found:
    print(article.code, article.title)

print("\n--- Ricerca con WHERE su categoria='Rete' e stato='pubblicato' ---")
vague = "è tutto molto lento"
vague_vec = embed_texts([vague])[0][0]

everywhere = (
    select(KbArticle)
    .where(KbArticle.status == "pubblicato")
    .order_by(KbArticle.embedding.cosine_distance(vague_vec))
    .limit(3)
)
only_network = (
    select(KbArticle)
    .where(KbArticle.status == "pubblicato", KbArticle.category == "Rete")
    .order_by(KbArticle.embedding.cosine_distance(vague_vec))
    .limit(3)
)

with Session(engine) as session:
    for label, q in (("tutta la KB (pubblicati)", everywhere), ("solo categoria Rete", only_network)):
        print(label)
        for article in session.scalars(q):
            print(f"  {article.category:18} {article.code}  {article.title}")
