"""Le due strategie di chunking su KB-VPN-001: lunghezza fissa con overlap e per sezioni ##.

Si lancia dalla radice del progetto: uv run python -m demo.ai05.02_chunk_fisso_e_per_sezioni
"""
import re

from app.rag import chunk_fixed, chunk_sections, clean_text, load_articles

# La regex di chunk_sections su un testo corto scritto apposta
text = "## Sintomi\nLa VPN cade.\n\n## Cause\nTimeout IPSec."
print(re.split(r"\n*## ", text))

article = next(a for a in load_articles() if a.code == "KB-VPN-001")
text = clean_text(article.content)

pieces = chunk_fixed(text)
print("\nStrategia A:", len(text), "caratteri,", len(pieces), "pezzi")
for number, piece in enumerate(pieces, start=1):
    print(f"pezzo {number} ({len(piece)} caratteri): {piece[:30]!r} ... {piece[-30:]!r}")
print("overlap rispettato:", all(a[-80:] == b[:80] for a, b in zip(pieces, pieces[1:])))

sections = chunk_sections(text)
print("\nStrategia B:", len(sections), "sezioni")
for title, body in sections:
    print(f"{title} ({len(body)} caratteri): {body[:50]!r}")
