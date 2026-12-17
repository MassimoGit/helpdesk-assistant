"""Schemi Pydantic per il triage automatico dei ticket (AI 2)."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.tickets import TicketPriority

# Le 13 categorie della colonna categorie.nome_categoria
TicketCategory = Literal[
    "Hardware",
    "Software",
    "Rete",
    "Account e accessi",
    "Stampanti",
    "PC e portatili",
    "Posta elettronica",
    "Gestionale",
    "VPN",
    "Wi-Fi",
    "Password",
    "Sicurezza",
    "Telefonia",
]


class TicketTriage(BaseModel):
    """Il triage di un ticket, nella forma che chiediamo al modello."""

    # extra="forbid": una chiave in più, non prevista, rende la risposta non valida
    model_config = ConfigDict(extra="forbid")

    category: TicketCategory
    priority: TicketPriority
    reason: str = Field(description="Perché questa priorità, in una frase e in italiano")
