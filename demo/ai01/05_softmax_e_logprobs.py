"""Softmax in Python puro, logprobs reali del modello e effetto della temperatura.

Si lancia dalla radice del progetto: uv run python -m demo.ai01.05_softmax_e_logprobs
"""
import math

from app.llm import EXTRA_BODY, MODEL, client


def softmax(logits, temperature=1.0):
    """Trasforma i logit in probabilità usando la temperatura."""
    scaled = [math.exp(x / temperature) for x in logits]
    total = sum(scaled)
    return [value / total for value in scaled]


logits_esempio = [2.0, 1.0, 0.0]
for temp in (0.2, 1.0, 5.0):
    probs = [round(p * 100, 1) for p in softmax(logits_esempio, temp)]
    print(f"Softmax T={temp}: {probs}%")

print("\n--- Confronto temperature reale con logprobs ---")
for temp in (0.0, 1.2):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "Completa con una sola parola: Il ticket è stato"}],
        max_tokens=10,
        temperature=temp,
        logprobs=True,
        top_logprobs=5,
        extra_body=EXTRA_BODY,
    )
    print(f"\nTemperatura {temp} -> risposta: {response.choices[0].message.content!r}")
    token_info = response.choices[0].logprobs.content[0]
    for item in token_info.top_logprobs:
        print(f"  {item.token!r:<14} {math.exp(item.logprob) * 100:5.1f}%")
