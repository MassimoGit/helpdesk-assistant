"""Mostra un caso di allucinazione, istruzioni chiare, few-shot e risposta JSON letta con json.loads.

Si lancia dalla radice del progetto: uv run python -m demo.ai01.06_allucinazioni_fewshot_json
"""
import json

from app.llm import EXTRA_BODY, MODEL, client

# 1. Allucinazione su codice interno inesistente vs regola "se non sai, dillo"
hallucination = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Qual è la procedura interna TA-994-ZETA di TecnoAssist?"}],
    max_tokens=120,
    extra_body=EXTRA_BODY,
)
print("Senza vincolo:", hallucination.choices[0].message.content)

guarded = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "Rispondi solo con fatti verificabili. Se non conosci un codice interno, dillo."},
        {"role": "user", "content": "Qual è la procedura interna TA-994-ZETA di TecnoAssist?"},
    ],
    max_tokens=100,
    extra_body=EXTRA_BODY,
)
print("Con vincolo:", guarded.choices[0].message.content)

# 2. Few-shot + formato JSON letto in Python
few_shot_messages = [
    {
        "role": "system",
        "content": (
            "Classifica il ticket scegliendo priority tra bassa, media, alta, critica. "
            'Rispondi SOLO con JSON valido: {"priority": "...", "reason": "..."}'
        ),
    },
    {"role": "user", "content": "Il mouse ha smesso di scorrere bene."},
    {"role": "assistant", "content": '{"priority": "bassa", "reason": "Guasto singolo non bloccante"}'},
    {"role": "user", "content": "Il server gestionale è fermo per tutta la sede."},
    {"role": "assistant", "content": '{"priority": "critica", "reason": "Blocco completo dell\'azienda"}'},
    {"role": "user", "content": "La VPN aziendale cade ogni 10 minuti per tre colleghi commerciali."},
]
classified = client.chat.completions.create(
    model=MODEL,
    messages=few_shot_messages,
    max_tokens=120,
    temperature=0,
    extra_body=EXTRA_BODY,
)
raw = classified.choices[0].message.content
print("\nRisposta JSON grezza:", raw)
data = json.loads(raw)
print("Dizionario Python:", data)
