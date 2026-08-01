import json
import os

KNOWLEDGE_FILE = "knowledge.json"


def offline_answer(question):
    if not os.path.exists(KNOWLEDGE_FILE):
        return None

    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
        knowledge = json.load(f)

    question = question.lower().strip()

    # Exact match
    if question in knowledge:
        return knowledge[question]

    # Partial match
    for key in knowledge:
        if key in question:
            return knowledge[key]

    return None

def save_knowledge(question, answer):
    import json
    import os

    if os.path.exists(KNOWLEDGE_FILE):
        with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
            knowledge = json.load(f)
    else:
        knowledge = {}

    knowledge[question.lower().strip()] = answer

    with open(KNOWLEDGE_FILE, "w", encoding="utf-8") as f:
        json.dump(knowledge, f, ensure_ascii=False, indent=4)
