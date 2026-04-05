from app.config.db import supabase

data = [
    {
        "brand": "See’s Candies",
        "industry": 5441,
        "city": "Los Angeles",
        "state": "California",
        "country": "USA",
        "foot_traffic": 500,
        "store_type": "mall",
        "is_competitor": False
    },
    {
        "brand": "Lindt",
        "industry": 5441,
        "city": "Austin",
        "state": "Texas",
        "country": "USA",
        "foot_traffic": 650,
        "store_type": "mall",
        "is_competitor": True
    }
]

res = supabase.table("stores").insert(data).execute()
print(res)