import re
from app.config.db import supabase


def clean_query(query: str):
    """
    Clean and sanitize SQL from LLM
    """
    # Remove markdown + semicolon
    query = (
        
        query.strip()
        .replace("```sql", "")
        .replace("```", "")
        .rstrip(";")
    )

    # Normalize curly quotes → straight quotes
    query = query.replace("’", "'").replace("‘", "'")

    # 🔥 Escape single quotes INSIDE string literals
    def escape_quotes(match):
        content = match.group(1)
        content = content.replace("'", "''")
        return f"'{content}'"

    query = re.sub(r"'([^']*)'", escape_quotes, query)

    return query


def run_sql(query: str):
    try:
        cleaned_query = clean_query(query)

        print("\n🧾 FINAL SQL:\n", cleaned_query)

        response = supabase.rpc(
            "execute_sql",
            {"query": cleaned_query}
        ).execute()

        if response.data:
            return {
                "status": "success",
                "rows": response.data
            }

        return {
            "status": "empty",
            "rows": []
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }