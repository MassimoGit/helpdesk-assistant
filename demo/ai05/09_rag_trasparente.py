"""Di chi e' la colpa: archiviati (retrieval), k (contesto), un secondo modello sullo stesso prompt. (AI 5B, solo letture)

Si lancia dalla radice del progetto: uv run python -m demo.ai05.09_rag_trasparente
"""

# --- pptp ---
def pptp():
    from app.rag import ask

    question = "Come si crea una connessione VPN PPTP con MS-CHAPv2?"
    for label, archived in (("senza archiviati (default)", False), ("con gli archiviati", True)):
        result = ask(question, include_archived=archived)
        print(label)
        for chunk in result.chunks:
            print(f"  {chunk.score:.4f}  {chunk.code}  {chunk.status}  {chunk.section_title}")
        print("  risposta:", result.answer)

# --- context ---
def context():
    from app.rag import ask

    question = "Cosa devo fare se la VPN cade ogni dieci minuti e quando devo scalare il problema?"
    for k in (1, 3, 8):
        result = ask(question, k=k)
        sections = [chunk.section_title for chunk in result.chunks]
        print(f"k={k}: {len(result.chunks)} chunk, {result.prompt_tokens} token in ingresso, costo {result.cost:.6f} $")
        print("  c'è la procedura di risoluzione:", "Procedura di risoluzione" in sections)
        # Solo per questa stampa: la risposta si taglia a 300 caratteri
        print("  risposta:", result.answer[:300])

# --- model_fault ---
def model_fault():
    from app.llm import EXTRA_BODY, MODEL, client
    from app.rag import ask

    question = "Il blocco VPN coinvolge la contabilità, ma la priorità è alta: quale SLA vale?"
    result = ask(question)
    print("chunk [1]:", result.chunks[0].text)
    print("DeepSeek:", result.answer)

    # Lo stesso prompt, passato a GLM, il modello più piccolo: si riusa result.prompt
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": result.prompt}],
        max_tokens=500,
        extra_body=EXTRA_BODY,
    )
    print("GLM:", response.choices[0].message.content)


if __name__ == "__main__":
    pptp()
    context()
    model_fault()
