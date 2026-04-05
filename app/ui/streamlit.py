import streamlit as st

from app.services.orchestrator import build_graph
from app.services.llm import OpenRouterLLM


st.set_page_config(page_title="Context Layer Demo", layout="wide")

st.title("🧠 Context-Aware Agent Demo")

# ------------------------
# ICP SIDEBAR
# ------------------------
st.sidebar.header("ICP")

icp = {
    "industry": st.sidebar.selectbox("Industry", ["Retail", "F&B", "SaaS"]),
    "region": st.sidebar.multiselect("Region", ["USA", "Europe", "Asia"]),
    "store_type": st.sidebar.selectbox("Store Type", ["Mall", "High Street", "Airport"])
}

# ------------------------
# USER INPUT (CHAT STYLE)
# ------------------------
query = st.text_area("Ask your question")

if st.button("Run"):

    llm = OpenRouterLLM()
    graph = build_graph()

    state = {
        "query": query,
        "icp": icp,
        "llm": llm
    }

    result = graph.invoke(state)

    st.divider()

    st.subheader("📊 Final Answer")
    st.write(result["answer"])

    with st.expander("🔍 Debug"):
        st.json(result)