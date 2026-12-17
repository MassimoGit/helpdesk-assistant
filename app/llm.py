"""Il client verso OpenRouter e le costanti del modello."""
from openai import OpenAI

from app.database import settings

MODEL = "z-ai/glm-5.3-flash"

# Parametri di OpenRouter che l'SDK openai non conosce: vanno in extra_body.
# GLM ragiona sempre e il ragionamento non si spegne: effort "minimal" lo riduce quasi a zero
REASONING = {"reasoning": {"effort": "minimal"}}

# Chi esegue davvero il modello: solo il provider wafer/us, senza ripiegare su altri
PROVIDER = {"provider": {"only": ["wafer/us"], "allow_fallbacks": False}}

# I due insieme: un dizionario nuovo con le chiavi di tutti e due
EXTRA_BODY = {**REASONING, **PROVIDER}

# Prezzi indicativi di MODEL su wafer/us in dollari per milione di token (usati per il confronto locale)
PRICE_IN = 0.042
PRICE_OUT = 0.184

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.openrouter_api_key.get_secret_value(),
)

# --- AI 2: DeepSeek, il modello dell'output strutturato ---
DEEPSEEK_MODEL = "deepseek/deepseek-v4.1-flash-1017"

# Il provider di DeepSeek: solo alibaba, senza ripiegare su altri
PROVIDER_CONFIG = {"provider": {"only": ["alibaba"], "allow_fallbacks": False}}

# DeepSeek ragiona per default, ma a differenza di GLM il ragionamento si può spegnere
NO_REASONING = {"reasoning": {"enabled": False}}

# L'extra_body di DeepSeek: come EXTRA_BODY lo è di GLM, ogni modello ha il suo
DEEPSEEK_BODY = {**PROVIDER_CONFIG, **NO_REASONING}


def json_schema_format(name, model_class):
    """Il response_format di OpenRouter per uno schema Pydantic: la risposta deve rispettarlo."""
    return {
        "type": "json_schema",
        "json_schema": {"name": name, "strict": True, "schema": model_class.model_json_schema()},
    }


# --- AI 4: gli embedding ---
EMBEDDING_MODEL = "mongodb/voyage-4-lite"


def embed_texts(texts, batch_size=20):
    """Gli embedding di una lista di testi, chiesti a lotti. Restituisce i vettori e il costo in dollari."""
    vectors = []
    cost = 0.0
    for start in range(0, len(texts), batch_size):
        response = client.embeddings.create(model=EMBEDDING_MODEL, input=texts[start:start + batch_size])
        vectors.extend(item.embedding for item in response.data)
        cost += response.usage.cost
    return vectors, cost
