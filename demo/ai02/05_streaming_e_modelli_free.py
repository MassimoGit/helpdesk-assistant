"""Dimostra lo streaming dei chunk con flush=True e una prova su un modello gratuito (:free).

Si lancia dalla radice del progetto: uv run python -m demo.ai02.05_streaming_e_modelli_free
"""
import time

from app.llm import DEEPSEEK_BODY, DEEPSEEK_MODEL, client

start = time.perf_counter()
first_piece, pieces, usage = None, 0, None

stream = client.chat.completions.create(
    model=DEEPSEEK_MODEL,
    messages=[{"role": "user", "content": "Spiega in tre frasi cos'è un firewall aziendale."}],
    max_tokens=200,
    stream=True,
    extra_body=DEEPSEEK_BODY,
)

for chunk in stream:
    if chunk.usage is not None:
        usage = chunk.usage
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta.content
    if delta:
        if first_piece is None:
            first_piece = time.perf_counter() - start
        pieces += 1
        print(delta, end="", flush=True)

total = time.perf_counter() - start
print(f"\n\nPrimo pezzo: {first_piece:.2f}s, totale: {total:.2f}s, chunk: {pieces}, costo: {usage.cost:.6f} $")

print("\n--- Prova singola su modello :free ---")
free_res = client.chat.completions.create(
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    messages=[{"role": "user", "content": "Dimmi in una riga a cosa serve una VPN."}],
    max_tokens=80,
)
print("Modello:", free_res.model)
print("Risposta:", free_res.choices[0].message.content)
