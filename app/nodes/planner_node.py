import json
import streamlit as st
import pandas as pd
def planner_node(state):
    llm = state["llm"]

    prompt = f"""
    You are supervisor agent for DAX platform, you will be provided - 
        - User query
        - Context feteched
    Develop a plan to anser the user query by understanding intent of query, problem statement 
    and provided context. Always reason and then develop a plan.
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
    - the architecture only allows single tool call for answer generation, your plan must fit into single tool call.

    Return ONLY JSON:
    {{
    "plan": "...",
    "tool": "...",
    "tool_input": "..."
    }}
    """
    

    
   
    st.markdown("""
    <style>

    .main {
        background-color: #0e1117;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    /* Card container */
    .card {
        background-color: #161b22;
        padding: 20px;
        border-radius: 14px;
        border: 1px solid #30363d;
        box-shadow: 0 2px 6px rgba(0,0,0,0.3);
        margin-bottom: 18px;
    }

    /* Section title */
    .section-title {
        font-size: 20px;
        font-weight: 600;
        margin-bottom: 12px;
    }

    /* Label text */
    .label {
        color: #8b949e;
        font-size: 13px;
    }

    /* Value text */
    .value {
        font-size: 16px;
        font-weight: 500;
    }

    /* Tool badge */
    .badge {
        background-color: #238636;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 12px;
        margin-right: 6px;
    }

    /* expander spacing */
    .streamlit-expanderHeader {
        font-size: 15px;
        font-weight: 500;
    }

    /* dataframe */
    [data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
    }

    </style>
    """, unsafe_allow_html=True)

    # ------------------ TITLE ------------------

    st.title("🧠 Fetched Agent Context from Context Layer(Context Slice)")

    # ------------------ ICP CARD ------------------

    icp = state["icp"]

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown('<div class="section-title">🎯 Ideal Customer Profile</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="label">Industry</div>
        <div class="value">{icp.get("industry")}</div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="label">Store Type</div>
        <div class="value">{icp.get("store_type")}</div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="label">Competitor</div>
        <div class="value">{icp.get("competitor")}</div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="label">Regions</div>
        <div class="value">{", ".join(icp.get("region", []))}</div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


    # ------------------ FIELDS TABLE ------------------

    fields_df = pd.DataFrame(state["context"]["fields"])

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown('<div class="section-title">📊 Available Data Fields</div>', unsafe_allow_html=True)

    st.dataframe(
        fields_df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown('</div>', unsafe_allow_html=True)


    # ------------------ TOOLS ------------------

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown('<div class="section-title">🛠 Tools</div>', unsafe_allow_html=True)

    for tool in state["context"]["tools"]:
        with st.expander(f"🔧 {tool['name']}"):
            st.markdown(f"""
            <div class="badge">agent tool</div>
            <br><br>
            {tool["description"]}
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
    
             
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