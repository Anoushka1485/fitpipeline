from langchain_community.embeddings import HuggingFaceEmbeddings

_embeddings = None


def get_embeddings():
    """Lazy-load sentence-transformers embeddings (free, runs locally)."""
    global _embeddings
    if _embeddings is None:
        _embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2",
            model_kwargs={"device": "cpu"},
        )
    return _embeddings


def embed_text(text: str) -> list[float]:
    return get_embeddings().embed_query(text)
