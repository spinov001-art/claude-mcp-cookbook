# Claude MCP Cookbook 🤖

> **15 ready-to-use MCP server examples** for building AI agents with Claude Desktop.

Stop reading MCP documentation. Start building.

## Why This Repo?

MCP (Model Context Protocol) lets Claude Desktop talk to external tools — APIs, databases, scrapers. But the official docs are abstract. **This cookbook gives you working code you can copy-paste.**

## Quick Start

```bash
git clone https://github.com/spinov001-art/claude-mcp-cookbook.git
cd claude-mcp-cookbook
pip install -r requirements.txt
python examples/web_scraper_server.py
```

Then add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "web-scraper": {
      "command": "python",
      "args": ["examples/web_scraper_server.py"]
    }
  }
}
```

## Examples

| # | Server | What It Does | Difficulty |
|---|--------|-------------|------------|
| 1 | Web Scraper | Scrape any URL, extract text/links | ⭐ Easy |
| 2 | Market Research | Company analysis from public data | ⭐⭐ Medium |
| 3 | News Monitor | Track topics across news sources | ⭐ Easy |
| 4 | GitHub Analyzer | Repo stats, trending repos, comparisons | ⭐ Easy |
| 5 | arXiv Search | Find research papers by topic | ⭐ Easy |
| 6 | SEO Auditor | Check page SEO, meta tags, speed | ⭐⭐ Medium |
| 7 | Data Pipeline | ETL from APIs to local database | ⭐⭐ Medium |
| 8 | Lead Generator | Find companies by industry/size | ⭐⭐ Medium |
| 9 | Social Monitor | Track brand mentions on HN/Reddit | ⭐⭐ Medium |
| 10 | PDF Analyzer | Extract and summarize PDF content | ⭐ Easy |
| 11 | API Tester | Test any REST API endpoint | ⭐ Easy |
| 12 | Code Reviewer | Static analysis + suggestions | ⭐⭐⭐ Advanced |
| 13 | DB Explorer | Query SQLite/PostgreSQL naturally | ⭐⭐ Medium |
| 14 | Email Drafter | Generate emails from templates | ⭐ Easy |
| 15 | Competitor Tracker | Monitor competitor changes | ⭐⭐⭐ Advanced |

## How MCP Works (30-Second Version)

```
You (Claude Desktop) → MCP Protocol → Your Server (Python) → External Data
```

Your server exposes "tools" that Claude can call. Claude decides when to use them based on your conversation.

## Example: Minimal MCP Server (10 lines)

```python
from mcp.server import Server
from mcp.types import Tool, TextContent

server = Server("my-server")

@server.tool("hello")
async def hello(name: str) -> list[TextContent]:
    return [TextContent(type="text", text=f"Hello, {name}!")]

if __name__ == "__main__":
    server.run()
```

## Requirements

- Python 3.10+
- `pip install mcp anthropic requests beautifulsoup4`
- Claude Desktop (free tier works)

## Related Projects

- [Awesome Web Scraping](https://github.com/spinov001-art/awesome-web-scraping) — 130+ scraping tools, 400+ weekly clones
- [AI Market Research Reports](https://github.com/spinov001-art/ai-market-research-reports) — 500+ free reports
- [MCP Servers Collection](https://github.com/spinov001-art/mcp-servers-collection) — Production MCP servers on Apify

## Need Custom MCP Servers?

I build production-grade MCP servers for companies. **📧 **spinov001@gmail.com** — custom quote in 2 hours**

---

⭐ **Star this repo** if you find it useful — more examples added weekly.

---

## Author

Built by Alex Spinov — I build production-grade web scrapers and data tools.

- [88+ ready-made scrapers on Apify](https://apify.com/knotless_cadence) — Reddit, YouTube, HN, Trustpilot, and more
- Custom scraper or API integration in 24-48h
- Email: **spinov001@gmail.com**
