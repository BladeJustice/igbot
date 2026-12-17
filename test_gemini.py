import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

PROMPT = """tell me sommething cool"""

def get_quote():
    response = client.models.generate_content(
        model="gemini-3.5-flash",   # check AI Studio for the current model name
        contents=PROMPT,
        # config={"response_mime_type": "application/json"},  # config is how you want the model to answer.
        config={
        "response_mime_type": "application/json", # automatically defines a keyname based on prompt
        "temperature": 0.0,   # higher = more varied, lower = more predictable
        "system_instruction": "YOu are a hacker which took down nasa systems",
}
    )
    return json.loads(response.text)

if __name__ == "__main__":
    print(get_quote())