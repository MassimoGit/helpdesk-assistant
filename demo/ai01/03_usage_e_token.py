"""Legge usage (token e costo reale) e confronta il costo in token tra italiano e inglese.

Si lancia dalla radice del progetto: uv run python -m demo.ai01.03_usage_e_token
"""
from app.llm import EXTRA_BODY, MODEL, PRICE_IN, PRICE_OUT, client

prompts = {
    "italiano": "La stampante del secondo piano non risponde ai comandi di rete da questa mattina.",
    "inglese": "The second-floor printer has not been responding to network commands since this morning.",
}

for label, text in prompts.items():
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": text}],
        max_tokens=60,
        extra_body=EXTRA_BODY,
    )
    usage = response.usage
    computed = (usage.prompt_tokens * PRICE_IN + usage.completion_tokens * PRICE_OUT) / 1_000_000
    print(f"[{label}] prompt={usage.prompt_tokens} tok, completion={usage.completion_tokens} tok")
    print(f"  calcolato={computed:.6f} $, usage.cost={usage.cost:.6f} $")
