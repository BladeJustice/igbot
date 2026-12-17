import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

PROMPT = """Write one short, original motivational quote (max 20 words).
Theme: discipline and growth.
Return ONLY JSON like: {"quote": "...", "author": "..."}
Use "Unknown" as the author if it's original.""" 

def get_quote():
    response = client.models.generate_content(
        model="gemini-3.5-flash",   # check AI Studio for the current model name
        contents=PROMPT,
        config={"response_mime_type": "application/json"},
    )
    return json.loads(response.text)

if __name__ == "__main__":
    print(get_quote())
