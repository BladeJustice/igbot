import os
from dotenv import load_dotenv
from google import genai

load_dotenv()                                   # reads .env and loads its lines
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Give me one Instagram caption about monsoon in Punjab.",
)
print(response.text)