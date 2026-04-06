import json
import streamlit as st
def planner_node(state):
    llm = state["llm"]

    prompt = f"""
    You are supervisor agent for DAX platform, you will be provided essential context and user query,
    develop a plan to answer the query based on given context and your intelligence(domain knowledge)

    User Query:
    {state['query']}

    ICP:
    {state['icp']}

    Available Fields:
    {state['context']['fields']}

    Available Tools:
    {state['context']['tools']}

    IMPORTANT:
    - Use brand name without apostrophe

    Return ONLY JSON:
    {{
    "plan": "...",
    "tool": "...",
    "tool_input": "..."
    }}
    """
    import streamlit as st

    
   
    st.write(state['context']['fields'])
    st.write(state['icp'])
    st.write(state['context']['tools'])
    
             
    response = llm.invoke(prompt)

    print("\n🧠 Raw LLM Response:\n", response)

    try:
        decision = json.loads(response)
    except:
        raise ValueError("LLM did not return valid JSON")

    state["plan"] = decision["plan"]
    st.write(state["plan"])
    state["tool"] = decision["tool"]
    state["tool_input"] = decision["tool_input"]

    print("\n🧠 Plan:\n", state["plan"])
    print("\n🛠 Tool:\n", state["tool"])

    return state
# import json
# def planner_node(state):
#     llm = state["llm"]

#     prompt = f"""
# You are a business analyst AI.

# User Query:
# {state['query']}

# ICP:
# {state['icp']}

# Available Fields:
# {state['context']['fields']}

# Available Tools:
# {state['context']['tools']}

# IMPORTANT:
# - Use ONLY the fields provided
# - Use ONLY the tools provided
# - IMPORTANT:
# - Use brand name "Sees Candies" (no apostrophe)

# Return ONLY JSON:
# {{
#   "plan": "...",
#   "tool": "sql_executor" or "buying_signals",
#   "tool_input": "SQL query or input"
# }}
# """

#     response = llm.invoke(prompt)

#     state["plan"] = response["plan"]
#     state["tool"] = response["tool"]
#     state["tool_input"] = response["tool_input"]  # simplify for POC

#     return state