
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

MODEL = "gemini-3.8-flash"

model = ChatGoogleGenerativeAI(model=MODEL)

reply = model.invoke("Say hello to the tiffin shop in one short line.")
print(reply.text)
