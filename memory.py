import json
import os

MEMORY_FILE = "memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_message(history):
    # صرف آخری 20 میسجز محفوظ رکھیں
    history = history[-20:]

    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(
            history,
            f,
            ensure_ascii=False,
            indent=2
        )


def clear_memory():
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump([], f)
