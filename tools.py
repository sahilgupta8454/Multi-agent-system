import langchain
from langchain.tools import tool
import requests 
from bs4 import BeautifulSoup
from tavily import TavilyClient  
import os 
from dotenv import load_dotenv
from rich import print, text 
load_dotenv()

tavily =TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@langchain.tools.tool
def web_search(query: str):
    """search the web for recent and relible information on a topic. Return Titles, URLs, and Snippets."""
    results = tavily.search(query = query,max_results=5)
    
    out = []
    for r in results['results']:
        out.append(
            f"Title: {r["title"]}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )
    return "\n----\n".join(out)

@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        response = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.text, 'html.parser')
        for tag in soup (["script", "style",  "footer", "nav"]):
            tag.decompose()
        return soup.get_text(separator="", strip=True) [:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
    
print(scrape_url.invoke("https://www.hindustantimes.com/real-estate/rohit-sharmas-real-estate-playbook-luxury-homes-premium-addresses-and-rental-income-101784386286262.html"))

    
