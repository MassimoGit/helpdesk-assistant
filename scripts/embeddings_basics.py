"""Le funzioni di MAT A: prodotto scalare, norma, similarità e distanza coseno."""
import math


def dot(a, b):
    """Il prodotto scalare di due vettori della stessa lunghezza."""
    return sum(x * y for x, y in zip(a, b))


def norm(vec):
    """La lunghezza di un vettore."""
    return math.sqrt(sum(x ** 2 for x in vec))


def cosine_similarity(a, b):
    """La similarità coseno: da -1 a 1, e 1 quando i vettori hanno la stessa direzione."""
    return dot(a, b) / (norm(a) * norm(b))


def cosine_distance(a, b):
    """La distanza coseno: 1 meno la similarità, quello che calcola <=> in pgvector."""
    return 1.0 - cosine_similarity(a, b)
