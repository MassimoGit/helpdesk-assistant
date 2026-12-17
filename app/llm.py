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
