"""Schemi Pydantic del RAG (AI 5B): un chunk recuperato e il risultato completo di una domanda."""
from pydantic import BaseModel


class RetrievedChunk(BaseModel):
    """Un chunk trovato dalla ricerca, con il suo punteggio (1 meno la distanza coseno dalla domanda)."""

    article_id: int
    code: str
    article_title: str
    section_title: str
    category: str
    status: str
    text: str
    score: float


class RagResult(BaseModel):
    """Tutto quello che succede in una domanda al RAG, nell'ordine in cui succede."""

    question: str
    chunks: list[RetrievedChunk]
    prompt: str
    answer: str
    # False quando il punteggio è sotto la soglia: la risposta è la frase fissa e il modello non è stato chiamato
    model_called: bool
    valid_citations: list[int]
    invalid_citations: list[int]
    prompt_tokens: int
    completion_tokens: int
    # Dollari: l'embedding della domanda più la risposta del modello
    cost: float
