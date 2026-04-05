# from langgraph.graph import StateGraph

# from app.services.nodes.retrieve_node import retrieve_node
# from app.services.nodes.planner_node import planner_node
# from app.services.nodes.tool_node import tool_node
# from app.services.nodes.answer_node import answer_node


# def build_graph():
#     graph = StateGraph(dict)

#     graph.add_node("retrieve", retrieve_node)
#     graph.add_node("plan", planner_node)
#     graph.add_node("tool", tool_node)
#     graph.add_node("answer", answer_node)

#     graph.set_entry_point("retrieve")

#     graph.add_edge("retrieve", "plan")
#     graph.add_edge("plan", "tool")
#     graph.add_edge("tool", "answer")

#     return graph.compile()

from langgraph.graph import StateGraph

from app.nodes.context_node import context_node
from app.nodes.retrieve_node import retrieve_node
from app.nodes.planner_node import planner_node
from app.nodes.tool_node import tool_node
from app.nodes.answer_node import answer_node


def build_graph():
    graph = StateGraph(dict)

    graph.add_node("context", context_node)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("plan", planner_node)
    graph.add_node("tool", tool_node)
    graph.add_node("answer", answer_node)

    graph.set_entry_point("context")

    graph.add_edge("context", "retrieve")
    graph.add_edge("retrieve", "plan")
    graph.add_edge("plan", "tool")
    graph.add_edge("tool", "answer")

    return graph.compile()