from app.services.orchestrator import build_graph
from app.services.llm import OpenRouterLLM

llm = OpenRouterLLM()
app = build_graph()

state = {
    "query": "Where should Sees Candies open new stores?",
    "icp": {
        "business_model": "B2C",
        "store_presence": "physical",
        "region": ["USA"],
        "competitors": ["Lindt", "Godiva"]
    },
    "llm": llm
}

result = app.invoke(state)

print("\n================ FINAL OUTPUT ================\n")
print(result["answer"])