"""Fa il triage dei ticket aperti con l'output strutturato, conta gli scarti e stampa il costo.

Si lancia dalla radice del progetto: uv run python -m scripts.triage
"""
import time

from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import DEEPSEEK_BODY, DEEPSEEK_MODEL, client, json_schema_format
from app.models import Ticket
from app.schemas import TicketTriage

# Dollari: se il costo reale supera questa somma lo script si ferma
BUDGET = 0.05

INSTRUCTIONS = "Fai il triage del ticket di helpdesk: scegli la categoria e la priorità, e spiega la scelta in una frase."

RESPONSE_FORMAT = json_schema_format("ticket_triage", TicketTriage)

# Una copia del client con più pazienza: 30 secondi di timeout e fino a 3 nuovi tentativi
triage_client = client.with_options(timeout=30, max_retries=3)

query = select(Ticket).where(Ticket.status == "aperto").order_by(Ticket.ticket_id)
with Session(engine) as session:
    tickets = session.scalars(query).all()


def ask_triage(description):
    """Una chiamata di triage: restituisce la risposta intera del modello."""
    return triage_client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=[
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": description},
        ],
        max_tokens=500,
        temperature=0,
        response_format=RESPONSE_FORMAT,
        extra_body=DEEPSEEK_BODY,
    )


valid = 0
discarded = 0
total_cost = 0.0
start = time.perf_counter()
for ticket in tickets:
    response = ask_triage(ticket.description)
    total_cost += response.usage.cost
    if total_cost > BUDGET:
        print(f"Budget di {BUDGET} $ superato: mi fermo.")
        break

    try:
        triage = TicketTriage.model_validate_json(response.choices[0].message.content)
    except ValidationError:
        discarded += 1
        print(f"Ticket {ticket.ticket_id}: scartato (finish_reason {response.choices[0].finish_reason})")
        continue
    valid += 1
    print(f"Ticket {ticket.ticket_id}: {triage.category}, {triage.priority} (nel database: {ticket.priority})")

elapsed = time.perf_counter() - start
print(f"Validi: {valid} su {len(tickets)}, scartati: {discarded}")
print(f"Costo totale (usage.cost): {total_cost:.6f} $, tempo {elapsed:.1f} s")
