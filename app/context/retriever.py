from app.context.vector_store import collection
from app.context.embeddings import embed


def retrieve(query: str, top_k: int = 7):
    query_embedding = embed(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    fields = []
    tools = []

    for meta in results["metadatas"][0]:
        if meta["type"] == "field":
            fields.append({
                "table": meta["table"],
                "column": meta["column"],
                "dtype": meta["dtype"],
                "description": meta["description"]
            })

        elif meta["type"] == "tool":
            tools.append({
                "name": meta["name"],
                "description": meta["description"]
            })
            

    return {
        "fields": fields,
        "tools": tools
    }