"""Dimostra i ruoli system/user/assistant e perché va rimandata tutta la conversazione.

Si lancia dalla radice del progetto: uv run python -m demo.ai01.02_ruoli_e_storia
"""
from app.llm import EXTRA_BODY, MODEL, client

# 1. Senza storia: la seconda chiamata non sa cosa hai chiesto nella prima
first = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "Sei un assistente helpdesk di TecnoAssist Srl. Rispondi in italiano."},
        {"role": "user", "content": "Il mio PC non si collega al Wi-Fi dell'ufficio."},
    ],
    max_tokens=120,
    extra_body=EXTRA_BODY,
)
first_reply = first.choices[0].message.content

no_history = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Qual era il mio problema?"}],
    max_tokens=80,
    extra_body=EXTRA_BODY,
)
print("Senza storia:", no_history.choices[0].message.content)

# 2. Con tutta la storia rimandata al modello
with_history = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "Sei un assistente helpdesk di TecnoAssist Srl. Rispondi in italiano."},
        {"role": "user", "content": "Il mio PC non si collega al Wi-Fi dell'ufficio."},
        {"role": "assistant", "content": first_reply},
        {"role": "user", "content": "Qual era il mio problema?"},
    ],
    max_tokens=80,
    extra_body=EXTRA_BODY,
)
print("Con storia:", with_history.choices[0].message.content)
