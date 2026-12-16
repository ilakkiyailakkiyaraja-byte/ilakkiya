# Import requests for the free DuckDuckGo API.
import requests
# Import LangChain's tool decorator.
from langchain.tools import tool
# Mark the function below as a tool.
@tool
# Define the free web search tool.
def web_search(query: str) -> str:
    # Tell the model what this tool does.
    """Search the web for a short answer. Free, no key."""
    # Ask DuckDuckGo for an instant answer.
    resp = requests.get("https://api.duckduckgo.com/", params={"q": query, "format": "json"}, timeout=10)
    # Return the heading or a friendly fallback.
    return resp.json().get("Heading") or "No instant answer"
# Call the search tool once.
print(web_search.invoke({"query": "Chennai"}))