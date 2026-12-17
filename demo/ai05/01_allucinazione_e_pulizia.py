"""La domanda senza contesto al modello, gli accenti con l'apostrofo negli articoli e clean_text.

Si lancia dalla radice del progetto: uv run python -m demo.ai05.01_allucinazione_e_pulizia
"""
from app.llm import EXTRA_BODY, MODEL, client
from app.rag import clean_text, load_articles

question = "A chi scala TecnoAssist un problema di VPN che cade su più clienti alla stessa ora, e con quale SLA? Rispondi in due frasi."
response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": question}],
    max_tokens=300,
    extra_body=EXTRA_BODY,
)
print(response.choices[0].message.content)

articles = load_articles()
lengths = [len(article.content) for article in articles]
print(len(articles), "articoli")
print(f"caratteri per articolo: minimo {min(lengths)}, medio {sum(lengths) // len(lengths)}, massimo {max(lengths)}")
print("archiviati:", [article.code for article in articles if article.status == "archiviato"])

for text in ("priorità", "priorita'", "più", "piu'", "è", "e'"):
    print(f"{text!r:12} compare in {sum(text in article.content for article in articles)} articoli")

# Un testo sporco scritto apposta: apostrofi al posto degli accenti, spazi doppi, righe vuote in più
dirty = "La causa piu'  comune e' un   timeout.   \n\n\n\nPerche' cade?  \n"
print(repr(clean_text(dirty)))

cleaned = [clean_text(article.content) for article in articles]
changed = sum(text != article.content for text, article in zip(cleaned, articles))
print("articoli cambiati dalla pulizia:", changed, "su", len(articles))
