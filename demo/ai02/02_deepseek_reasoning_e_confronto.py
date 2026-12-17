"""Confronta DeepSeek con ragionamento acceso vs spento e tre modelli diversi sullo stesso prompt.

Si lancia dalla radice del progetto: uv run python -m demo.ai02.02_deepseek_reasoning_e_confronto
"""
import time

from app.llm import DEEPSEEK_BODY, DEEPSEEK_MODEL, EXTRA_BODY, MODEL, PROVIDER_CONFIG, client

QUESTION = "Il server di stampa non assegna gli indirizzi IP alle stampanti di rete: elenca tre cause probabili."

print("--- DeepSeek: ragionamento acceso vs spento ---")
for label, extra in (("acceso", PROVIDER_CONFIG), ("spento", DEEPSEEK_BODY)):
    start = time.perf_counter()
    res = client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=[{"role": "user", "content": QUESTION}],
        max_tokens=300,
        extra_body=extra,
    )
    elapsed = time.perf_counter() - start
    r_tok = res.usage.completion_tokens_details.reasoning_tokens
    print(f"[{label}] tempo={elapsed:.2f}s, reasoning_tokens={r_tok}, costo={res.usage.cost:.6f} $")

print("\n--- Confronto tra tre modelli ---")
models = [
    ("GLM 5.3 Flash", MODEL, EXTRA_BODY),
    ("DeepSeek v4.1 Flash", DEEPSEEK_MODEL, DEEPSEEK_BODY),
    ("Qwen 3.6 35B A3B", "qwen/qwen3.6-35b-a3b", {"reasoning": {"enabled": False}}),
]
for label, model_id, extra in models:
    start = time.perf_counter()
    res = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": QUESTION}],
        max_tokens=180,
        temperature=0,
        extra_body=extra,
    )
    elapsed = time.perf_counter() - start
    print(f"[{label}] provider={res.provider}, tempo={elapsed:.2f}s, costo={res.usage.cost:.6f} $")
