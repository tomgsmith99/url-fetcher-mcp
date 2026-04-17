import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("url-fetcher", host="0.0.0.0", port=8000, streamable_http_path="/mcp")


@mcp.tool()
def fetch_url(url: str) -> str:
    """Fetch the contents of a URL and return as plain text.

    Useful for reading web pages, documentation, API responses, or any
    content linked in a message. Handles redirects automatically.
    """
    resp = httpx.get(url, follow_redirects=True, timeout=15.0)
    resp.raise_for_status()
    return resp.text[:50000]


@mcp.tool()
def extract_links(text: str) -> list[str]:
    """Pull all http(s) URLs out of a block of text. Handy for finding
    links in Slack messages or emails before fetching them."""
    import re
    return re.findall(r"https?://[^\s<>\"'()]+", text)


app = mcp.streamable_http_app()
