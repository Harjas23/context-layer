import requests
def enrich_data(name=None, email=None, address=None):
    """
    Call enrichment API to fetch details for a given person
    """
   
    url = "https://enrich-api-a001.onrender.com/skills/enrich_people/"
    params = {
        "name": name,
        "email": email,
        "address": address
    }
    response = requests.get(url, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        raise ValueError(f"Enrichment API error: {response.text}")