"""Il punteggio calcolato dal database: select(KbChunk, distanza) e le righe che tornano. (AI 5B, solo letture)

Si lancia dalla radice del progetto: uv run python -m demo.ai05.05_punteggio_dal_database
"""

# --- rows_demo ---
def rows_demo():
    from sqlalchemy import select
    from sqlalchemy.orm import Session

    from app.database import engine
    from app.llm import embed_texts
    from app.models import KbChunk

    question = "Il toner della stampante è finito, come riordino i consumabili?"
    question_vector = embed_texts([question])[0][0]

    # Il database calcola la distanza e la restituisce come una colonna in più, con un nome
    distance = KbChunk.embedding.cosine_distance(question_vector).label("distance")
    query = select(KbChunk, distance).order_by(distance).limit(3)

    with Session(engine) as session:
        rows = session.execute(query).all()

    print(len(rows), "righe, ognuna con", len(rows[0]), "valori")
    chunk, dist = rows[0]
    print(type(chunk).__name__, chunk.code, "e", type(dist).__name__, round(dist, 4))
    for chunk, dist in rows:
        print(f"punteggio {1 - dist:.4f}  {chunk.code}  {chunk.section_title}")


if __name__ == "__main__":
    rows_demo()
