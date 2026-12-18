"""I punteggi dentro e fuori dominio, la soglia in ask e il filtro per categoria. (AI 5B, solo letture)

Si lancia dalla radice del progetto: uv run python -m demo.ai05.10_soglia_e_categoria
"""

# --- scores ---
def scores():
    GROUPS = {
        "nel dominio": [
            "A chi scala TecnoAssist un problema di VPN che cade su più clienti alla stessa ora, e con quale SLA?",
            "Cosa faccio se arriva una email con un allegato che sembra phishing?",
            "Come si ripristina l'autenticatore MFA dopo il cambio del telefono?",
            "Come verifico che i backup notturni siano andati a buon fine?",
            "Come si disattiva l'account di una persona che ha lasciato l'azienda?",
            "Perché il gestionale non salva le fatture elettroniche?",
            "Il portatile non carica la batteria, cosa controllo?",
            "Quanto tempo ho per risolvere un ticket critico?",
        ],
        "fuori dominio": [
            "Come si prepara la carbonara?",
            "Che tempo farà domani a Cagliari?",
            "Chi ha vinto i mondiali di calcio del 2006?",
            "Come si risolve un'equazione di secondo grado?",
            "Consigliami un film da guardare stasera.",
        ],
        "al confine": [
            "Come installo Linux sul portatile aziendale?",
            "Come configuro una VPN su un telefono Android?",
        ],
    }

    from app.rag import retrieve

    scores = {}
    for group, questions in GROUPS.items():
        scores[group] = []
        for question in questions:
            chunks, _ = retrieve(question, k=1)
            scores[group].append(chunks[0].score)
            print(f"{group:14} {chunks[0].score:.4f}  {chunks[0].code:11} {question[:48]}")

    print()
    for group, values in scores.items():
        print(f"{group}: da {min(values):.4f} a {max(values):.4f}")

# --- ask_below ---
def ask_below():
    from app.rag import ask

    for question in ("Come si prepara la carbonara?", "Come installo Linux sul portatile aziendale?"):
        result = ask(question)
        print(question)
        print(f"  primo chunk: {result.chunks[0].score:.4f} {result.chunks[0].code}, modello chiamato: {result.model_called}")
        print("  risposta:", result.answer)
        print(f"  token: {result.prompt_tokens} + {result.completion_tokens}, costo {result.cost:.6f} $")

    # La stessa domanda su Linux con una soglia più alta, passata a ask
    result = ask("Come installo Linux sul portatile aziendale?", min_score=0.7)
    print("con min_score=0.7, modello chiamato:", result.model_called, "-", result.answer)

# --- category ---
def category():
    from app.rag import ask

    question = "Dopo l'aggiornamento non funziona più niente, cosa faccio?"
    for category in (None, "Gestionale"):
        result = ask(question, category=category)
        print("categoria:", category)
        for chunk in result.chunks:
            print(f"  {chunk.score:.4f}  {chunk.code}  {chunk.category:18} {chunk.section_title}")
        # Solo per questa stampa: la risposta si taglia a 260 caratteri
        print("  risposta:", result.answer[:260])


if __name__ == "__main__":
    scores()
    ask_below()
    category()
