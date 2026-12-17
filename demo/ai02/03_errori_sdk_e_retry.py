"""Mostra la gerarchia degli errori dell'SDK openai e la configurazione di timeout e retry.

Si lancia dalla radice del progetto: uv run python -m demo.ai02.03_errori_sdk_e_retry
"""
import openai

from app.llm import DEEPSEEK_BODY, DEEPSEEK_MODEL, client


def safe_call(custom_client, model_id, extra):
    """Cattura gli errori HTTP dell'SDK dal caso più specifico al più generale."""
    try:
        return custom_client.chat.completions.create(
            model=model_id,
            messages=[{"role": "user", "content": "Ciao"}],
            max_tokens=20,
            extra_body=extra,
        )
    except openai.AuthenticationError as err:
        print(f"AuthenticationError ({err.status_code}): chiave non valida")
    except openai.NotFoundError as err:
        print(f"NotFoundError ({err.status_code}): modello o rotta inesistente")
    except openai.BadRequestError as err:
        print(f"BadRequestError ({err.status_code}): richiesta non valida")
    except openai.RateLimitError as err:
        print(f"RateLimitError ({err.status_code}): troppi tentativi o limite raggiunto")
    except openai.APIStatusError as err:
        print(f"APIStatusError ({err.status_code}): altro errore dal server")
    return None


fast_client = client.with_options(timeout=15.0, max_retries=1)

# 1. Chiave sbagliata -> AuthenticationError (401)
wrong_key = fast_client.with_options(api_key="sk-or-chiave-sbagliata")
safe_call(wrong_key, DEEPSEEK_MODEL, DEEPSEEK_BODY)

# 2. Modello inesistente -> NotFoundError / BadRequestError (400/404)
safe_call(fast_client, "deepseek/modello-che-non-esiste", DEEPSEEK_BODY)

# 3. Parametro non valido su GLM -> BadRequestError (400)
safe_call(fast_client, "z-ai/glm-5.3-flash", {"reasoning": {"enabled": False}})
