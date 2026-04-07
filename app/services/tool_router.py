from app.tools.sql_executor import run_sql
from app.tools.enrich import enrich_data
from app.tools.buying_signals import buying_signals
import streamlit as st # optional if you have it


def execute_tool(tool_name, tool_input):
    if tool_name == "sql_executor":
        st.write("Tool Selected: SQL Executor")
        return run_sql(tool_input)
    elif tool_name == "enrich":
        st.write("Tool Selected: Enrichment API")
        return enrich_data(tool_input)
    elif tool_name == "buying_signals":
        st.write("Tool Selected: Buying Signals")
        return buying_signals(tool_input)

    else:
        raise ValueError(f"Unknown tool: {tool_name}")