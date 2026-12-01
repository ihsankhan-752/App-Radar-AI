import os
from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def search_play_store(query: str) -> str:
    """Search Google Play Store (play.google.com) for competing Android apps, ratings, and descriptions. Pass concise app or category keywords."""
    try:
        response = tavily.search(
            query=query,
            search_depth="advanced",
            max_results=5,
            include_domains=["play.google.com"],
            include_raw_content=False,
        )
        results = response.get("results", [])
        if not results:
            return "No Google Play Store results found."

        formatted = []
        for item in results:
            formatted.append(
                f"Title: {item.get('title', 'N/A')}\n"
                f"URL: {item.get('url', 'N/A')}\n"
                f"Snippet: {item.get('content', 'N/A')}"
            )
        return "\n\n---\n\n".join(formatted)
    except Exception as e:
        return f"Google Play Store search error: {e}"

    


@tool 
def search_appstore(query: str)->str:
    """Search AppStore (apps.apple.com) for competing iOS apps, ratings, and descriptions. Pass concise app or category keywords."""
    try:
        response = tavily.search(
            query=query,
            search_depth="advanced",
            max_results=5,
            include_domains=["apps.apple.com"],
            include_raw_content=False,
        )
        results = response.get("results", [])
        if not results:
            return "No App Store results found."

        formatted = []
        for item in results:
            formatted.append(
                f"Title: {item.get('title', 'N/A')}\n"
                f"URL: {item.get('url', 'N/A')}\n"
                f"Snippet: {item.get('content', 'N/A')}"
            )
        return "\n\n---\n\n".join(formatted)
    except Exception as e:
        return f"App Store search error: {e}"



@tool
def search_reddit_reviews(query: str) -> str:
    """Search Reddit (reddit.com). Pass concise app or category keywords."""
    try:
            response = tavily.search(
                query=query,
                search_depth="advanced",
                max_results=5,
                include_domains=["reddit.com"],
                include_raw_content=False,
            )
            results = response.get("results", [])
            if not results:
                return "No Reddit results found."
    
            formatted = []
            for item in results:
                formatted.append(
                    f"Title: {item.get('title', 'N/A')}\n"
                    f"URL: {item.get('url', 'N/A')}\n"
                    f"Snippet: {item.get('content', 'N/A')}"
                )
            return "\n\n---\n\n".join(formatted)
    except Exception as e:
            return f"Reddit search error: {e}"
    