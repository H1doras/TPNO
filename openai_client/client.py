# openai_client/client.py
import requests
from config import OPENAI_API_KEY

API_URL = "https://api.openai.com/v1/chat/completions"

def ask_openai(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "gpt-4o-mini",   # можно поменять на другой
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 400
    }
    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Ошибка при запросе к OpenAI: {e}"
