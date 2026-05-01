def retrieve_docs(vectordb, query, product):
    results = vectordb.similarity_search(query, k=5)

    # filter by product
    filtered = [
        doc for doc in results
        if doc.metadata["source"] == product
    ]

    return filtered