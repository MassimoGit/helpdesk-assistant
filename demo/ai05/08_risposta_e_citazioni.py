"""La risposta di DeepSeek, la regex delle citazioni e il risultato intero di ask come JSON. (AI 5B, solo letture)

Si lancia dalla radice del progetto: uv run python -m demo.ai05.08_risposta_e_citazioni
"""

# --- answer_manual ---
def answer_manual():
    from app.llm import DEEPSEEK_BODY, DEEPSEEK_MODEL, client
    from app.rag import build_prompt, retrieve

    question = "A chi scala TecnoAssist un problema di VPN che cade su più clienti alla stessa ora, e con quale SLA?"
    chunks, _ = retrieve(question)
    response = client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=[{"role": "user", "content": build_prompt(question, chunks)}],
        max_tokens=500,
        extra_body=DEEPSEEK_BODY,
    )
    print(response.choices[0].message.content)
    print(response.usage.prompt_tokens, "token in ingresso,", response.usage.completion_tokens, "in uscita")

# --- findall_demo ---
def findall_demo():
    import re

    answer = "Si apre un'escalation [1]. Lo SLA è di 8 ore [2], ridotto a 4 ore per la contabilità [1]."
    print(re.findall(r"\[\d+\]", answer))
    print(re.findall(r"\[(\d+)\]", answer))

# --- citations_hand ---
def citations_hand():
    from app.rag import read_citations

    # Una risposta scritta a mano, non del modello: cita [1] e [3], che esistono, e un [7] che non esiste
    answer = "L'escalation va al team Reti e Sicurezza [1]. Lo SLA è di 8 ore [3] e la procedura sta nel manuale [7]. Vale anche per il caso [1]."
    valid, invalid = read_citations(answer, 3)
    print("valide:", valid)
    print("inesistenti:", invalid)

# --- ask_demo ---
def ask_demo():
    from app.rag import ask
    from app.schemas import RagResult

    result = ask("A chi scala TecnoAssist un problema di VPN che cade su più clienti alla stessa ora, e con quale SLA?")
    print("domanda:", result.question)
    for number, chunk in enumerate(result.chunks, start=1):
        print(f"  [{number}] {chunk.score:.4f}  {chunk.code}  {chunk.section_title}")
    print("prompt:", len(result.prompt), "caratteri, modello chiamato:", result.model_called)
    print("risposta:", result.answer)
    print("citazioni valide:", result.valid_citations, "inesistenti:", result.invalid_citations)
    print(f"token: {result.prompt_tokens} in ingresso, {result.completion_tokens} in uscita, costo {result.cost:.6f} $")

    # Un risultato che esce dal modulo diventa JSON e si può rileggere
    data = result.model_dump_json()
    print(len(data), "caratteri di JSON")
    print("riletto uguale:", RagResult.model_validate_json(data) == result)


if __name__ == "__main__":
    answer_manual()
    findall_demo()
    citations_hand()
    ask_demo()
