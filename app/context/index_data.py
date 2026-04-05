import json
from app.context.vector_store import collection
from app.context.embeddings import embed


def index_fields():
    with open("data/fields.json", "r") as f:
        fields = json.load(f)

    for i, fdata in enumerate(fields):
        text = f"""
        Fields includes - 
        Column {fdata['column_name']} in table {fdata['table_name']}.

        Meaning: {fdata['description']}

        Example: {fdata.get('example', '')}


        """

        collection.add(
            ids=[f"field_{i}"],
            embeddings=[embed(text)],
            documents=[text],
            metadatas=[{
                "type": "field",
                "table": fdata["table_name"],
                "column": fdata["column_name"],
                "dtype": fdata["dtype"],
                "description": fdata["description"]
            }]
        )

    print("✅ Fields indexed")


def index_tools():
    with open("data/tools.json", "r") as f:
        tools = json.load(f)

    for i, t in enumerate(tools):
        text = f"""
        Tool {t['name']}.

        Purpose: {t['description']}

        This tool helps in answering business and expansion-related queries.
        """

        collection.add(
            ids=[f"tool_{i}"],
            embeddings=[embed(text)],
            documents=[text],
            metadatas=[{
                "type": "tool",
                "name": t["name"],
                "description": t["description"]
            }]
        )

    print("✅ Tools indexed")


if __name__ == "__main__":
    print("🚀 Indexing...\n")

    index_fields()
    index_tools()

    print("\n✅ Done")