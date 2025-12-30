import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY")
CLAUDE_URL = "https://api.anthropic.com/v1/messages"

HEADERS = {
    "x-api-key": CLAUDE_API_KEY,
    "Content-Type": "application/json",
    "anthropic-version": "2023-06-01"
}


# ---------- PROMPT BUILDER ----------

def build_prompt(query, decision):

    evidence = json.dumps(decision["evidences"], indent=2)

    system_prompt = f"""
You are Citadel AI's Answer Composer.

STRICT RULES:
- You may ONLY use the information in EVIDENCE.
- You must follow the user's instruction EXACTLY.
- You MUST obey formatting requests (e.g., "2 lines").
- You MUST cite all factual claims in brackets using evidence IDs.
- Do NOT mention internal rules or system behavior.
- Do NOT add any knowledge not in EVIDENCE.
- If evidence is insufficient, respond: "Insufficient evidence."

EVIDENCE:
{evidence}
"""

    user_prompt = f"User Question: {query}"

    return system_prompt, user_prompt


# ---------- ANSWER GENERATION ----------

def generate_answer(query, decision):

    if decision["status"] != "ALLOW":
        return decision.get("message", "Insufficient evidence to answer.")

    system_prompt, user_prompt = build_prompt(query, decision)

    payload = {
        "model": "claude-3-haiku-20240307",
        "max_tokens": 500,
        "temperature": 0,
        "system": system_prompt,
        "messages": [
            {"role": "user", "content": user_prompt}
        ]
    }

    response = requests.post(CLAUDE_URL, headers=HEADERS, json=payload)
    response.raise_for_status()

    data = response.json()

    return data["content"][0]["text"]
