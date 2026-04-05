import requests
from app.config.settings import OPENROUTER_API_KEY


class OpenRouterLLM:
    def __init__(self):
        self.api_key = OPENROUTER_API_KEY
        self.url = "https://openrouter.ai/api/v1/chat/completions"

    def invoke(self, prompt: str):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "HTTP-Referer": "http://localhost",
            "X-Title": "context-layer-demo",
            "Content-Type": "application/json"
        }

        body = {
            "model": "nvidia/nemotron-3-super-120b-a12b:free",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        response = requests.post(self.url, headers=headers, json=body)

        data = response.json()

        if "choices" not in data:
            raise ValueError(f"❌ OpenRouter Error: {data}")

        return data["choices"][0]["message"]["content"]