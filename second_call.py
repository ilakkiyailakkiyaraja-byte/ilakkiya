from google import genai
model="gemini-3.8-flash"
client=genai.client()
reply=client.interactions.create(model=MODEL,input="say hello tothe tiffin shop in one short line.")
print(reply.output_text)
