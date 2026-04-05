# from app.context.retriever import retrieve

# def retrieve_node(state):
#     query = state["query"]

#     context = retrieve(query)

#     print("\n📍 Retrieved Context:\n", context)

#     state["context"] = context
#     return state

from app.context.retriever import retrieve


def retrieve_node(state):
    query = state["enriched_query"]

    context = retrieve(query)

    state["context"] = context
    return state