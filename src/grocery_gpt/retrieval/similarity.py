from math import sqrt
import numpy as np

def cosine_similarity(first: list[float], second: list[float]) -> float:
    """Return how similar two vectors are, from -1 to 1."""
    if len(first) != len(second):
        raise ValueError("Vectors must have the same number of values.")

    first_v = np.array(first)
    second_v = np.array(second)
    product = np.dot(first_v, second_v)
    first_magnitude = np.linalg.norm(first_v)
    second_magnitude = np.linalg.norm(second_v)

    if first_magnitude == 0 or second_magnitude == 0:
        raise ValueError(f'One of the vectors has magnitude zero')
    return product / (first_magnitude * second_magnitude)