"""I metadati di un chunk e la ricerca sui chunk salvati in kb_chunk (da lanciare dopo scripts.index_chunks).

Si lancia dalla radice del progetto: uv run python -m demo.ai05.04_metadati_e_primo_assaggio
"""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import embed_texts
from app.models import KbArticle, KbChunk
from app.rag import build_chunks, load_articles
from scripts.embeddings_basics import cosine_distance

articles = load_articles()
chunks = [chunk for article in articles for chunk in build_chunks(article)]
print(len(chunks), "chunk da", len(articles), "articoli")
for key, value in chunks[3].items():
    print(f"{key:14} {value!r}"[:90])

with Session(engine) as session:
    total = session.scalar(select(func.count()).select_from(KbChunk))
print(total, "chunk in kb_chunk")

question = "quanto tempo ho per risolvere un ticket VPN critico della contabilità?"
question_vector = embed_texts([question])[0][0]

top_articles = select(KbArticle).order_by(KbArticle.embedding.cosine_distance(question_vector)).limit(3)
top_chunks = select(KbChunk).order_by(KbChunk.embedding.cosine_distance(question_vector)).limit(3)

with Session(engine) as session:
    print("articoli interi")
    for article in session.scalars(top_articles):
        score = 1 - cosine_distance(question_vector, article.embedding)
        print(f"  {score:.4f}  {article.code}  {article.title}")
    print("chunk")
    for chunk in session.scalars(top_chunks):
        score = 1 - cosine_distance(question_vector, chunk.embedding)
        print(f"  {score:.4f}  {chunk.code}  {chunk.section_title}")
