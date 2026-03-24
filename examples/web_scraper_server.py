"""MCP Server: Web Scraper — scrape any URL and extract text, links, or metadata."""
import json
import requests
from bs4 import BeautifulSoup

try:
    from mcp.server import Server
    from mcp.types import Tool, TextContent
    HAS_MCP = True
except ImportError:
    HAS_MCP = False
    print("Install mcp: pip install mcp")

def scrape_url(url: str, extract: str = "text") -> dict:
    """Scrape a URL and extract text, links, or metadata."""
    headers = {"User-Agent": "Mozilla/5.0 (compatible; MCPBot/1.0)"}
    resp = requests.get(url, headers=headers, timeout=15)
    soup = BeautifulSoup(resp.text, "html.parser")

    if extract == "links":
        links = [{"text": a.get_text(strip=True), "href": a.get("href", "")}
                 for a in soup.find_all("a", href=True)[:50]]
        return {"url": url, "links_count": len(links), "links": links}
    elif extract == "meta":
        title = soup.title.string if soup.title else ""
        desc = ""
        meta_desc = soup.find("meta", attrs={"name": "description"})
        if meta_desc:
            desc = meta_desc.get("content", "")
        return {"url": url, "title": title, "description": desc}
    else:
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()
        text = soup.get_text(separator="\n", strip=True)[:5000]
        return {"url": url, "text_length": len(text), "text": text}

if HAS_MCP:
    server = Server("web-scraper")

    @server.tool("scrape")
    async def scrape(url: str, extract: str = "text") -> list:
        result = scrape_url(url, extract)
        return [TextContent(type="text", text=json.dumps(result, indent=2))]

    if __name__ == "__main__":
        server.run()
else:
    if __name__ == "__main__":
        result = scrape_url("https://example.com", "meta")
        print(json.dumps(result, indent=2))
