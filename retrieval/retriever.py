from retrieval.embeddings import model


def retrieve(
    query,
    vector_store,
    k=3
):
    """
    Retrieve the most relevant chunks for a query.
    """

    query_embedding = model.encode(query)

    results = vector_store.search(
        query_embedding,
        k
    )

    return results
