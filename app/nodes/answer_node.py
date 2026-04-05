# def answer_node(state):
#     llm = state["llm"]

#     plan = state.get("plan", "")
#     tool_result = state.get("tool_result", {})

#     prompt = f"""
# You are a business strategy analyst.

# PLAN:
# {plan}

# TOOL RESULT:
# {tool_result}

# TASK:
# - Convert raw SQL output into insights
# - Rank best expansion cities
# - Explain reasoning (foot traffic, opportunity)
# - Give final recommendation list
# """

#     response = llm.invoke(prompt)

#     state["answer"] = response
#     return state

# def answer_node(state):
#     llm = state["llm"]

#     prompt = f"""
# You are a business analyst.

# PLAN:
# {state['plan']}

# DATA:
# {state['tool_output']}   # (also fix mismatch below)

# TASK:
# Give final expansion recommendation in simple terms.
# """

#     response = llm.invoke(prompt)

#     state["final_answer"] = response   # ✅ FIXED KEY

#     return state

def answer_node(state):
    llm = state["llm"]

    plan = state.get("plan", "")
    data = state.get("tool_output", "")

    prompt = f"""
You are a senior business strategy analyst.

You will be given a PLAN and DATA.

PLAN:
{plan}

DATA:
{data}

---

TASK:
Convert this into a final business recommendation.

---

STRICT RULES:
- Do NOT write SQL
- Do NOT show code
- Do NOT include markdown blocks
- Do NOT repeat system instructions
- Do NOT explain reasoning steps

---

OUTPUT FORMAT:
Only return:

1. Final recommendation in 5-7 lines
2. Actionable business decision
3. No technical artifacts
"""

    response = llm.invoke(prompt)

    state["final_answer"] = response
    return state