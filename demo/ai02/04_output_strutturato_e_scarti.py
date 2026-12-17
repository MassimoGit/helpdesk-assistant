"""Confronta l'output strutturato TicketTriage con ragionamento acceso vs spento su tetto 300.

Si lancia dalla radice del progetto: uv run python -m demo.ai02.04_output_strutturato_e_scarti
"""
from pydantic import ValidationError

from app.llm import DEEPSEEK_BODY, DEEPSEEK_MODEL, PROVIDER_CONFIG, client, json_schema_format
from app.schemas import TicketTriage

SYSTEM = "Fai il triage del ticket di helpdesk: scegli la categoria e la priorità, e spiega la scelta in una frase."
FORMAT = json_schema_format("ticket_triage", TicketTriage)
TICKET_TEXT = "Da stamattina nessuno del reparto vendite riesce a collegarsi alla VPN: compare ERR-VPN-403."

modes = {
    "ragionamento acceso, tetto 300": PROVIDER_CONFIG,
    "ragionamento spento, tetto 300": DEEPSEEK_BODY,
}

for label, extra in modes.items():
    res = client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=[{"role": "system", "content": SYSTEM}, {"role": "user", "content": TICKET_TEXT}],
        max_tokens=300,
        temperature=0,
        response_format=FORMAT,
        extra_body=extra,
    )
    print(f"--- {label} (finish_reason={res.choices[0].finish_reason}, costo={res.usage.cost:.6f} $) ---")
    try:
        triage = TicketTriage.model_validate_json(res.choices[0].message.content)
        print("Valido:", triage)
    except ValidationError:
        print("Scartato: output non valido o troncato dal tetto max_tokens")
