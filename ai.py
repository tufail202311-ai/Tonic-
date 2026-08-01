import requests
from settings import GEMINI_API_KEY
from memory import load_memory, save_message
from offline import offline_answer, save_knowledge

URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}"

def ask_ai(prompt):
    # پہلے آف لائن نالج چیک کریں
    offline = offline_answer(prompt)
    if offline:
        return offline

    headers = {
        "Content-Type": "application/json"
    }

    history = load_memory()

    history.append({
        "role": "user",
        "parts": [
            {
                "text": prompt
            }
        ]
    })

    data = {
        "system_instruction": {
            "parts": [
                {
                    "text": "You are Tonic, an intelligent AI assistant. Reply in the same language as the user. Remember previous conversation and give clear answers."
                }
            ]
        },
        "contents": history,
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1024
        }
    }

    try:
        response = requests.post(
            URL,
            headers=headers,
            json=data,
            timeout=15
        )

        response.raise_for_status()

        result = response.json()

        reply = result["candidates"][0]["content"]["parts"][0]["text"]

        history.append({
            "role": "model",
            "parts": [
                {
                    "text": reply
                }
            ]
        })

        save_message(history)

        save_knowledge(prompt, reply)

        return reply

    except Exception:
        offline = offline_answer(prompt)
        if offline:
            return offline

        return "Sorry sir, I cannot answer because there is no internet and I don't have this information yet."
