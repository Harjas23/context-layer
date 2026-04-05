from app.nodes.context_node import context_node
from app.nodes.retrieve_node import retrieve_node
from app.nodes.planner_node import planner_node
from app.nodes.tool_node import tool_node
from app.nodes.answer_node import answer_node

def run_pipeline(state):

    state = context_node(state)
    state = retrieve_node(state)
    state = planner_node(state)
    state = tool_node(state)
    state = answer_node(state)

    return state