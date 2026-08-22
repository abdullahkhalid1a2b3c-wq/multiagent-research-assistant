import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient

# Load environment variables from .env file
load_dotenv()


@tool
def web_search(query: str, max_results: int = 5) -> str:
    """
    Search the web for up-to-date information on a given topic using Tavily API.
    
    Args:
        query (str): The search query string.
        max_results (int): Maximum number of search results to return (default is 5).
        
    Returns:
        str: Formatted string containing title, URL, and snippet for each result.
    """
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return "Error: TAVILY_API_KEY not found in environment variables."

    try:
        client = TavilyClient(api_key=api_key)
        response = client.search(query=query, max_results=max_results)
        
        results = response.get("results", [])
        if not results:
            return f"No results found for query: '{query}'"

        formatted_results = []
        for i, res in enumerate(results, 1):
            title = res.get("title", "No Title")
            url = res.get("url", "No URL")
            content = res.get("content", "No Content")
            formatted_results.append(f"[{i}] {title}\nURL: {url}\nSnippet: {content}\n")

        return "\n".join(formatted_results)

    except Exception as e:
        return f"Error executing search query '{query}': {str(e)}"


@tool
def scrape_url(url: str, max_length: int = 4000) -> str:
    """
    Fetch and scrape readable text content from a given URL.
    
    Args:
        url (str): The target webpage URL to scrape.
        max_length (int): Maximum character length of returned text content (default 4000).
        
    Returns:
        str: Cleaned and structured text content of the webpage.
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers, timeout=12)
        response.raise_for_status()

        # Parse HTML content
        soup = BeautifulSoup(response.text, "html.parser")

        # Remove irrelevant elements
        for element in soup(["script", "style", "nav", "footer", "header", "noscript", "iframe", "svg", "form"]):
            element.decompose()

        # Extract text separated by newlines
        text = soup.get_text(separator="\n", strip=True)

        # Normalize multiple empty lines
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        cleaned_text = "\n".join(lines)

        if not cleaned_text:
            return f"Warning: No readable text content found at URL {url}"

        # Truncate to max_length to prevent LLM context overflow
        if len(cleaned_text) > max_length:
            cleaned_text = (
                cleaned_text[:max_length]
                + f"\n\n[... Content truncated to {max_length} characters ...]"
            )

        return cleaned_text

    except requests.exceptions.RequestException as e:
        return f"HTTP Request Error scraping URL {url}: {str(e)}"
    except Exception as e:
        return f"Unexpected Error scraping URL {url}: {str(e)}"
