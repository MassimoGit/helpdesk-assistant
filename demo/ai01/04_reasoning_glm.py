"""Confronta le modalità di ragionamento su GLM: default, disattivato (errore) e effort minimal.

Si lancia dalla radice del progetto: uv run python -m demo.ai01.04_reasoning_glm
"""
import openai

from app.llm import EXTRA_BODY, MODEL, PROVIDER, client

PROMPT = "Un router impiega 2 secondi a riavviarsi. Quanto tempo serve per 3 riavvii?"

# 1. Default del modello (senza limitare il reasoning)
r_default = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": PROMPT}],
    max_tokens=150,
    extra_body=PROVIDER,
)
print("Default - reasoning_tokens:", r_default.usage.completion_tokens_details.reasoning_tokens)

# 2. Ragionamento spento: su GLM OpenRouter restituisce BadRequestError (400)
try:
    client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": PROMPT}],
        max_tokens=150,
        extra_body={**PROVIDER, "reasoning": {"enabled": False}},
    )
except openai.BadRequestError as error:
    print("Spento (400 atteso su GLM):", error.message)

# 3. effort='minimal': EXTRA_BODY del corso
r_minimal = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": PROMPT}],
    max_tokens=150,
    extra_body=EXTRA_BODY,
)
print("Minimal - reasoning_tokens:", r_minimal.usage.completion_tokens_details.reasoning_tokens)
print("Risposta minimal:", r_minimal.choices[0].message.content)
