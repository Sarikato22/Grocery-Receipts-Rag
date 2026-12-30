import ollama

EMBEDDING_MODEL = "embeddinggemma"


def embed_text(text: str) -> list[float]:
    """Turn one piece of text into an embedding vector."""
    if not text.strip():
        raise ValueError(f"Text is empty {text}")

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=text,
    )
    return response["embeddings"][0]