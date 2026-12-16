
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API KEY NOT FOUND!")
    exit()

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.8-flash"

print("Gemini Connected!")

reply = client.interactions.create(
    model=MODEL,
    input="You are a tiffin order agent. Give one next small action for order: 2 idli. End with DONE when complete."
)

print(reply.output_text)
