import os
import sys
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.tools import web_search, scrape_url

def test_web_search():
    print("=" * 50)
    print("TEST 1: Testing Web Search Tool (Tavily)...")
    print("=" * 50)
    
    query = "LangChain Python framework features"
    print(f"Executing web_search with query: '{query}'...")
    
    # Invoking web_search tool using standard LangChain tool invocation syntax
    result = web_search.invoke({"query": query, "max_results": 3})
    
    print("\n--- Search Results ---")
    print(result)
    return result

def test_scrape_url():
    print("\n" + "=" * 50)
    print("TEST 2: Testing Web Scraper Tool (BeautifulSoup)...")
    print("=" * 50)
    
    test_url = "https://httpbin.org/html"
    print(f"Executing scrape_url with URL: '{test_url}'...")
    
    # Invoking scrape_url tool using standard LangChain tool invocation syntax
    result = scrape_url.invoke({"url": test_url, "max_length": 500})
    
    print("\n--- Scraped Content ---")
    print(result)

if __name__ == "__main__":
    print("Starting verification of multi-agent tools...\n")
    search_res = test_web_search()
    test_scrape_url()
    print("\n" + "=" * 50)
    print("Tool Verification Finished!")
    print("=" * 50)
