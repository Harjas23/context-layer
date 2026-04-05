from app.tools.sql_executor import run_sql
from app.tools.enrich import enrich_data
 # optional if you have it


def execute_tool(tool_name, tool_input):
    if tool_name == "sql_executor":
        return run_sql(tool_input)
    elif tool_name == "enrich":
        return enrich_data(tool_input)
    

    else:
        raise ValueError(f"Unknown tool: {tool_name}")