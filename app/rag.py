"""Il RAG scritto a mano. AI 5A: caricare gli articoli, pulirli e spezzarli in chunk."""
import re

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import KbArticle


def load_articles():
    """Tutti gli articoli della knowledge base, in ordine di id (anche gli archiviati)."""
    with Session(engine) as session:
        return session.scalars(select(KbArticle).order_by(KbArticle.article_id)).all()


# Gli articoli scrivono l'accento con l'apostrofo (piu', e', priorita'): dopo una vocale l'apostrofo sta al suo posto
ACCENTS = {"a'": "à", "e'": "è", "i'": "ì", "o'": "ò", "u'": "ù"}


def clean_text(text):
    """Pulizia minima: accenti veri, niente spazi doppi o a fine riga, al massimo una riga vuota di fila."""
    # Tre parole vogliono l'accento acuto: perché, poiché, né. Vanno prima delle altre
    text = re.sub(r"([Pp]erch|[Pp]oich)e'", r"\1é", text)
    text = text.replace("ne'", "né")
    for plain, accented in ACCENTS.items():
        text = text.replace(plain, accented)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" +\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def chunk_fixed(text, size=400, overlap=80):
    """Strategia A: pezzi di al massimo size caratteri, ognuno ricomincia overlap caratteri prima della fine del precedente."""
    pieces = []
    step = size - overlap
    for start in range(0, len(text), step):
        pieces.append(text[start:start + size])
        if start + size >= len(text):
            break
    return pieces


def chunk_sections(text):
    """Strategia B: una coppia (titolo della sezione, testo) per ogni titolo ## dell'articolo."""
    sections = []
    # Il primo elemento di split è la stringa vuota prima del primo ##
    for part in re.split(r"\n*## ", text.strip())[1:]:
        title, body = part.split("\n", 1)
        sections.append((title.strip(), body.strip()))
    return sections


def build_chunks(article):
    """I chunk di un articolo, uno per sezione: un dizionario con il testo e i metadati."""
    chunks = []
    for position, (section_title, body) in enumerate(chunk_sections(clean_text(article.content)), start=1):
        chunks.append({
            "article_id": article.article_id,
            "code": article.code,
            "article_title": clean_text(article.title),
            "section_title": section_title,
            "position": position,
            "category": article.category,
            "status": article.status,
            "text": body,
        })
    return chunks


def chunk_embedding_text(chunk):
    """Il testo di cui si calcola l'embedding: titolo dell'articolo e della sezione davanti al testo del chunk."""
    return f"{chunk['article_title']} - {chunk['section_title']}\n\n{chunk['text']}"
