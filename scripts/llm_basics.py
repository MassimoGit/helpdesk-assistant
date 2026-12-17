"""Riassume la descrizione di 5 ticket aperti e stampa token e costo per ticket e in totale.

Si lancia dalla radice del progetto: uv run python -m scripts.llm_basics
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.llm import EXTRA_BODY, MODEL, PRICE_IN, PRICE_OUT, client
from app.models import Ticket

# Dollari: se il costo reale supera questa somma lo script si ferma
BUDGET = 0.05

query = select(Ticket).where(Ticket.status == "aperto").order_by(Ticket.ticket_id).limit(5)
with Session(engine) as session:
    tickets = session.scalars(query).all()

total_cost = 0.0
for ticket in tickets:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "Riassumi il ticket in una frase di al massimo venti parole."},
            {"role": "user", "content": ticket.description},
        ],
        max_tokens=100,
        extra_body=EXTRA_BODY,
    )
    usage = response.usage
    # Il costo calcolato dai prezzi, e quello che OpenRouter dichiara in usage.cost
    computed = (usage.prompt_tokens * PRICE_IN + usage.completion_tokens * PRICE_OUT) / 1_000_000
    total_cost += usage.cost

    print(f"Ticket {ticket.ticket_id}: {response.choices[0].message.content}")
    print(f"  token {usage.prompt_tokens} + {usage.completion_tokens}, costo calcolato {computed:.6f} $, usage.cost {usage.cost:.6f} $")

    if total_cost > BUDGET:
        print(f"Budget di {BUDGET} $ superato: mi fermo.")
        break

print(f"Costo totale (usage.cost): {total_cost:.6f} $")
