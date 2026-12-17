"""Confronta 10 chiamate singole contro 1 chiamata in lotto sui primi 10 articoli di kb_articoli.

Si lancia dalla radice del progetto: uv run python -m demo.ai04.03_batch_vs_singole
"""
import time

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import EMBEDDING_MODEL, client
from app.models import KbArticle

with Session(engine) as session:
    articles = session.scalars(select(KbArticle).order_by(KbArticle.article_id).limit(10)).all()
texts = [f"{article.title}\n\n{article.content}" for article in articles]

start = time.perf_counter()
for text in texts:
    client.embeddings.create(model=EMBEDDING_MODEL, input=[text])
one_by_one = time.perf_counter() - start

start = time.perf_counter()
client.embeddings.create(model=EMBEDDING_MODEL, input=texts)
together = time.perf_counter() - start

print(f"10 chiamate, una per articolo: {one_by_one:.2f} s")
print(f"1 chiamata con tutti e 10:     {together:.2f} s")
