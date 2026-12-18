"""retrieve e build_prompt: i chunk trovati e il prompt stampato (righe lunghe tagliate solo nella stampa). (AI 5B, solo letture)

Si lancia dalla radice del progetto: uv run python -m demo.ai05.06_retrieve_e_prompt
"""

# --- retrieve_hook ---
def retrieve_hook():
    from app.rag import retrieve

    question = "A chi scala TecnoAssist un problema di VPN che cade su più clienti alla stessa ora, e con quale SLA?"
    chunks, cost = retrieve(question)
    for chunk in chunks:
        print(f"{chunk.score:.4f}  {chunk.code}  {chunk.section_title}")
    print(f"costo dell'embedding della domanda: {cost:.6f} $")
    print(type(chunks[0]).__name__)

# --- prompt_print ---
def prompt_print():
    from app.rag import build_prompt, retrieve

    question = "A chi scala TecnoAssist un problema di VPN che cade su più clienti alla stessa ora, e con quale SLA?"
    chunks, _ = retrieve(question)
    prompt = build_prompt(question, chunks)

    print(len(prompt), "caratteri")
    for line in prompt.splitlines():
        # Solo per questa stampa: le righe più lunghe di 100 caratteri si tagliano
        print(line if len(line) <= 100 else line[:100] + " [...]")


if __name__ == "__main__":
    retrieve_hook()
    prompt_print()
