"""Verifica che i vettori siano normalizzati (norma = 1) e valuta le 10 coppie in italiano.

Si lancia dalla radice del progetto: uv run python -m demo.ai04.02_norma_e_dieci_coppie
"""
from app.llm import EMBEDDING_MODEL, client
from scripts.embeddings_basics import cosine_similarity, dot, norm

sample = ["la stampante non stampa", "problema di stampa", "password scaduta"]
sample_res = client.embeddings.create(model=EMBEDDING_MODEL, input=sample)
sample_vecs = [item.embedding for item in sample_res.data]

for sentence, vector in zip(sample, sample_vecs):
    print(f"norma {norm(vector):.6f}  {sentence}")
print(f"prodotto scalare:  {dot(sample_vecs[0], sample_vecs[1]):.6f}")
print(f"similarità coseno: {cosine_similarity(sample_vecs[0], sample_vecs[1]):.6f}")

print("\n--- Dieci coppie in ordine di somiglianza ---")
pairs = [
    ("simili", "La stampante non stampa", "Il documento resta bloccato nella coda di stampa"),
    ("diverse", "La stampante non stampa", "Il monitor non si accende"),
    ("simili", "Ho dimenticato la password", "Non ricordo più le credenziali per accedere"),
    ("diverse", "Ho dimenticato la password", "Vorrei ordinare un nuovo mouse"),
    ("simili", "Il portatile si spegne da solo", "Il notebook si riavvia continuamente"),
    ("diverse", "Il Wi-Fi è lento", "Il Wi-Fi funziona perfettamente"),
    ("simili", "La VPN si disconnette ogni dieci minuti", "Il collegamento remoto cade a intervalli regolari"),
    ("diverse", "Il toner della stampante è finito", "La ricetta della carbonara"),
    ("simili", "Non arrivano le email", "La posta in entrata non viene recapitata"),
    ("diverse", "Il cliente chiede una fattura", "Il server è spento da stamattina"),
]

sentences = []
for _, first, second in pairs:
    sentences.extend([first, second])

vectors = [item.embedding for item in client.embeddings.create(model=EMBEDDING_MODEL, input=sentences).data]
results = []
for index, (expected, first, second) in enumerate(pairs):
    similarity = cosine_similarity(vectors[2 * index], vectors[2 * index + 1])
    results.append((similarity, expected, first, second))

for similarity, expected, first, second in sorted(results, reverse=True):
    print(f"{similarity:.4f}  {expected:8} {first} / {second}")
