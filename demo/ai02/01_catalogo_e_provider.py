"""Legge il catalogo pubblico di OpenRouter e gli endpoint provider di DeepSeek (senza chiave).

Si lancia dalla radice del progetto: uv run python -m demo.ai02.01_catalogo_e_provider
"""
import requests

COURSE_MODELS = (
    "z-ai/glm-5.3-flash",
    "deepseek/deepseek-v4.1-flash-1017",
    "~deepseek/deepseek-flash-latest",
    "openai/gpt-6-luna",
    "qwen/qwen3.6-35b-a3b",
    "nvidia/nemotron-3-ultra-550b-a55b:free",
)

answer = requests.get("https://openrouter.ai/api/v1/models", timeout=30)
answer.raise_for_status()
models = {model["id"]: model for model in answer.json()["data"]}
print(f"Totale modelli su OpenRouter: {len(models)}\n")

wanted_caps = ("tools", "response_format", "structured_outputs")
for model_id in COURSE_MODELS:
    model = models.get(model_id)
    if model is None:
        print(f"{model_id}: non trovato nel catalogo")
        continue
    price_in = float(model["pricing"]["prompt"]) * 1_000_000
    price_out = float(model["pricing"]["completion"]) * 1_000_000
    capabilities = [name for name in wanted_caps if name in model["supported_parameters"]]
    print(model_id)
    print(f"  {price_in:.4f} / {price_out:.4f} $ per milione, contesto {model['context_length']:,}")
    print("  capacità:", ", ".join(capabilities) or "nessuna tra quelle richieste")

print("\n--- Endpoint per deepseek/deepseek-v4.1-flash-1017 ---")
ep_res = requests.get(
    "https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash-1017/endpoints",
    timeout=30,
)
ep_res.raise_for_status()
for endpoint in ep_res.json()["data"]["endpoints"]:
    p_in = float(endpoint["pricing"]["prompt"]) * 1_000_000
    p_out = float(endpoint["pricing"]["completion"]) * 1_000_000
    print(
        f"  tag={endpoint['tag']:<14} provider={endpoint['provider_name']:<16} "
        f"in={p_in:.4f} out={p_out:.4f}"
    )
