import streamlit as st
from app.services.llm import OpenRouterLLM 
from app.orchestrator import run_pipeline

st.set_page_config(page_title="Context Layer Demo", layout="wide")

st.title("🧠 RAG Based Context Stitching")

# ------------------------
# ICP SIDEBAR
# ------------------------
st.sidebar.header("ICP")

icp = {
    "industry": st.sidebar.selectbox("Industry", ["B2C", "B2B"]),
    "region": st.sidebar.multiselect("Region", ["USA", "Canada"]),
    "store_type": st.sidebar.selectbox("Store Type", ["Phsical", "Online","Online and Physical"]),
    "competitor":st.sidebar.text_input("Competitor")
}




# ------------------------
# CHAT INPUT
# ------------------------
query = st.text_area("Ask your question")

if st.button("Run"):
    st.spinner("Thinking...")
    st.sidebar.write("Agent has learnt about Sees Candies")
    st.sidebar.write(f"**Sees candies primary business model is {icp['industry']}**")
    st.sidebar.write(f"**Sees candies operates in {icp['region']}**")
    st.sidebar.write(f"**Sees candies store type is {icp['store_type']}**")
    st.sidebar.write(f"**Sees candies competitor is {icp['competitor']}**")

    # OPTIONAL: if you still use LLM later
    llm = OpenRouterLLM()
  # or OpenRouterLLM()

    state = {
        "query": query,
        "icp": icp,
        "llm": llm
    }

    result = run_pipeline(state)   # ✅ FIXED CALL

    st.divider()

    st.subheader("📊 Final Answer")
    st.write(result["final_answer"])

    with st.expander("🔍 Debug"):
        st.json(result)