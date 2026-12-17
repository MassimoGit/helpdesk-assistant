"""Il coseno con una domanda precisa: articolo intero, pezzi della strategia A, sezioni della B, e con il titolo davanti.

Si lancia dalla radice del progetto: uv run python -m demo.ai05.03_articolo_pezzi_sezioni_e_titolo
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import embed_texts
from app.models import KbArticle
from app.rag import build_chunks, chunk_embedding_text, chunk_fixed, chunk_sections, clean_text, load_articles
from scripts.embeddings_basics import cosine_distance, cosine_similarity

# Parte 1: articolo intero contro pezzi A e sezioni B
question = "a chi scalo se la VPN cade su più clienti alla stessa ora?"
with Session(engine) as session:
    article = session.scalar(select(KbArticle).where(KbArticle.code == "KB-VPN-001"))

text = clean_text(article.content)
pieces = chunk_fixed(text)
sections = chunk_sections(text)

# Una sola chiamata: la domanda, i pezzi della strategia A e le sezioni della B
vectors, _ = embed_texts([question] + pieces + [body for _, body in sections])
question_vector = vectors[0]
piece_vectors = vectors[1:1 + len(pieces)]
section_vectors = vectors[1 + len(pieces):]

print(f"articolo intero:           {cosine_similarity(question_vector, article.embedding):.4f}")
for number, vector in enumerate(piece_vectors, start=1):
    print(f"A, pezzo {number}:               {cosine_similarity(question_vector, vector):.4f}")
for (title, _), vector in zip(sections, section_vectors):
    print(f"B, {title + ':':25} {cosine_similarity(question_vector, vector):.4f}")

# Parte 2: tutti i chunk, senza e con il titolo davanti
chunks = [chunk for article in load_articles() for chunk in build_chunks(article)]
question = "a chi passo il problema se il roaming Wi-Fi resta lento?"
question_vector = embed_texts([question])[0][0]

bare = [chunk["text"] for chunk in chunks]
titled = [chunk_embedding_text(chunk) for chunk in chunks]
for label, texts in (("solo il testo", bare), ("titolo e sezione davanti", titled)):
    # 60 testi per chiamata invece di 20: per una prova va bene, il lotto non cambia i vettori
    vectors, _ = embed_texts(texts, batch_size=60)
    ranked = sorted(zip(chunks, vectors), key=lambda pair: cosine_distance(question_vector, pair[1]))
    print(label)
    for chunk, vector in ranked[:3]:
        print(f"  {1 - cosine_distance(question_vector, vector):.4f}  {chunk['code']}  {chunk['section_title']}")
    # Dove arriva il chunk giusto: la sezione Escalation e SLA di KB-WIFI-003
    place, (chunk, vector) = next(
        (i, pair) for i, pair in enumerate(ranked, start=1)
        if pair[0]["code"] == "KB-WIFI-003" and pair[0]["section_title"] == "Escalation e SLA"
    )
    score = 1 - cosine_distance(question_vector, vector)
    print(f"  il chunk giusto (KB-WIFI-003, Escalation e SLA): {score:.4f}, al posto {place} su {len(ranked)}")
