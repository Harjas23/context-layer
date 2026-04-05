from app.context.retriever import retrieve

query = "Where should See’s Candies open new stores in USA?"

context = retrieve(query)

print("\n🔹 Retrieved Fields:\n")
for f in context["fields"]:
    print(f)

print("\n🔹 Retrieved Tools:\n")
for t in context["tools"]:
    print(t)