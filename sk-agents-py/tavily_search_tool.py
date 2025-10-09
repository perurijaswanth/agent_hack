import requests
from config import TAVILY_API_KEY
from semantic_kernel.functions import kernel_function
from typing import Annotated

class TavilySearchTool:
    @kernel_function(description="Search the web using Tavily API")
    async def search(self, search_query: Annotated[str, "Search query"]) -> Annotated[str, "search results"]:
        url = "https://api.tavily.com/search"
        headers = {"Authorization": f"Bearer {TAVILY_API_KEY}"}
        params = {"query": search_query}
        response = requests.post(url, headers=headers, json=params)
        if response.status_code == 200:
            data = response.json()
            results = data.get("results", [])
            if results and "content" in results[0]:
                content = results[0]["content"]
                short_answer = content.split(".")[0] + "."
                return short_answer
            return "No results found."
        else:
            return f"Error: {response.status_code} - {response.text}"
