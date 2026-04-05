# from app.services.tool_router import execute_tool

# def tool_node(state):
#     tool = state["tool"]
#     tool_input = state["tool_input"]

#     print("\n⚙️ Executing Tool:", tool)
#     print("\n📥 Input:\n", tool_input)

#     output = execute_tool(tool, tool_input)

#     print("\n📤 Output:\n", output)

#     # 🔥 STANDARD KEY (use same everywhere)
#     state["tool_result"] = output

#     return state
from app.services.tool_router import execute_tool


def tool_node(state):
    output = execute_tool(
        state["tool"],
        state["tool_input"]
    )

    state["tool_output"] = output
    return state