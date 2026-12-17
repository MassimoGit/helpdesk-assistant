"""Prima chiamata a OpenRouter e controllo di max_tokens / finish_reason.

Si lancia dalla radice del progetto: uv run python -m demo.ai01.01_prima_chiamata
"""
from app.llm import EXTRA_BODY, MODEL, client

response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Cos'è un ticket di helpdesk? Rispondi in due righe."}],
    max_tokens=150,
    extra_body=EXTRA_BODY,
)
print("Modello:", response.model)
print("Risposta:", response.choices[0].message.content)
print("finish_reason:", response.choices[0].finish_reason)

print("\n--- Tetto basso (max_tokens=12) ---")
short = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Spiega in dettaglio come funziona una VPN aziendale."}],
    max_tokens=12,
    extra_body=EXTRA_BODY,
)
print("Risposta:", short.choices[0].message.content)
print("finish_reason:", short.choices[0].finish_reason)
