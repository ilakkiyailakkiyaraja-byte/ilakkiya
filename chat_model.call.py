from langchain_google_genai import ChatGoogleGenerativeAI
MODEL="gemini-3.8-flash"
model=ChatGoogleGenerativeAI(model=MODEL)
reply=model.invoke("say hello to the tiffin shop in one short line.")
print(reply.content)
