"""Fa una domanda alla knowledge base e stampa il RagResult in modo leggibile.

Si lancia dalla radice del progetto: uv run python -m scripts.ask
"""
from app.rag import ask

# Cambia la domanda, e metti una categoria (per esempio "VPN") per cercare solo lì
QUESTION = "A chi scala TecnoAssist un problema di VPN che cade su più clienti alla stessa ora, e con quale SLA?"
CATEGORY = None

result = ask(QUESTION, category=CATEGORY)

print("Domanda:", result.question)
print()
print("Chunk recuperati:")
for number, chunk in enumerate(result.chunks, start=1):
    print(f"  [{number}] punteggio {chunk.score:.4f}  {chunk.code}  {chunk.article_title} - {chunk.section_title}")
print()
print("Risposta:")
print(result.answer)
print()
print("Citazioni valide:", result.valid_citations, " inesistenti:", result.invalid_citations)
print(f"Modello chiamato: {result.model_called}   token: {result.prompt_tokens} + {result.completion_tokens}   costo: {result.cost:.6f} $")
