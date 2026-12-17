"""Primo embedding con OpenRouter e confronto tra dimensions=1024 e dimensions=512.

Si lancia dalla radice del progetto: uv run python -m demo.ai04.01_primo_embedding_e_dimensioni
"""
from app.llm import EMBEDDING_MODEL, client
from scripts.embeddings_basics import cosine_similarity

sentences = ["la stampante non stampa", "problema di stampa", "password scaduta"]
response = client.embeddings.create(model=EMBEDDING_MODEL, input=sentences)

print("provider:", response.provider)
print("vettori ricevuti:", len(response.data), "con indici", [item.index for item in response.data])

first = response.data[0].embedding
print("dimensioni:", len(first), "tipo:", type(first).__name__)
print("primi cinque numeri:", [round(number, 4) for number in first[:5]])
print("token:", response.usage.prompt_tokens, f"costo: {response.usage.cost:.8f} $")

print("\n--- Confronto 1024 vs 512 dimensioni ---")
for dimensions in (1024, 512):
    res = client.embeddings.create(model=EMBEDDING_MODEL, input=sentences, dimensions=dimensions)
    vectors = [item.embedding for item in res.data]
    similarity = cosine_similarity(vectors[0], vectors[1])
    print(f"dimensions={dimensions}: {len(vectors[0])} numeri per vettore, coseno={similarity:.4f}")
