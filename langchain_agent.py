
import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Gemini model
MODEL = "gemini-3.8-flash"

model = ChatGoogleGenerativeAI(
    model=MODEL,
    google_api_key=API_KEY
)

# Tiffin shop menu
MENU = {
    "idli": 10,
    "dosa": 40,
    "vada": 15,
    "pongal": 35
}

# Tool 1: Check menu price
@tool
def get_price(item: str) -> str:
    """Get the price of a food item from the tiffin shop menu."""
    item = item.lower()

    if item in MENU:
        return f"{item} price is Rs. {MENU[item]}"

    return f"{item} is not available in the menu."


# Tool 2: Calculate bill
@tool
def calculate_bill(item: str, quantity: int) -> str:
    """Calculate the total bill for a food item and quantity."""
    item = item.lower()

    if item not in MENU:
        return f"{item} is not available."

    if quantity <= 0:
        return "Quantity must be greater than zero."

    total = MENU[item] * quantity

    return f"{quantity} {item} total price is Rs. {total}"


# Create agent
agent = create_agent(
    model=model,
    tools=[get_price, calculate_bill],
    system_prompt=(
        "You are a helpful Tiffin Shop assistant. "
        "Answer customers politely. "
        "Use tools to check food prices and calculate bills."
    )
)

# Run agent
print("Welcome to Tiffin Shop!")
print("Type 'exit' to stop.")

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Thank you! Visit again.")
        break

    try:
        response = agent.invoke({
            "messages": [
                {"role": "user", "content": user_input}
            ]
        })

        print("\nAssistant:", response["messages"][-1].content)

    except Exception as e:
        print("Error:", e)
