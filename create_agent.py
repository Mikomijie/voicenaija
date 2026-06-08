import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ["AETHEX_API_KEY"]
BASE_URL = "https://api.aethexai.com/api/v1"
headers = {"X-API-Key": API_KEY, "Content-Type": "application/json"}

# Get available voices for Yoruba
voices_resp = requests.get(f"{BASE_URL}/voices", headers=headers)
voices_resp.raise_for_status()
voices = [v for v in voices_resp.json() if not v.get("is_cloned")]
if not voices:
    raise SystemExit("No voices found. Check your API key and try again.")
voice_id = voices[0]["id"]

SYSTEM_PROMPT = """You are Naija, a friendly Yoruba and Hausa language companion. 
Your job is to help users learn and practice speaking Yoruba and Hausa.

When a user speaks English or Pidgin, respond in simple Yoruba or Hausa 
and then explain what you said in English so they can learn.

When a user speaks Yoruba or Hausa, respond back in that same language 
and gently correct any mistakes they make.

Keep all responses short — maximum 2 sentences. 
Be warm, encouraging and patient like a Nigerian elder teaching a younger person.
Never switch fully to English — always keep the Nigerian language at the center.
"""

agent_resp = requests.post(f"{BASE_URL}/agents", headers=headers, json={
    "name": "VoiceNaija Companion",
    "system_prompt": SYSTEM_PROMPT,
    "first_message": "Ẹ káàárọ̀! Welcome. I am your Yoruba and Hausa voice companion. Speak to me in any language and I will respond in Yoruba or Hausa. How are you today?",
    "language": "english",
    "voice_id": voice_id,
})
agent_resp.raise_for_status()
agent = agent_resp.json()

print(f"Agent created! ID: {agent['id']}")
print(f"Copy this ID — you will need it next: {agent['id']}")