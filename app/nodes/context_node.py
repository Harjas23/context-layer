def context_node(state):
    query = state["query"]

    state["enriched_query"] = f"""
User Query:
{query}


"""

    return state