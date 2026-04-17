# url-fetcher-mcp

A tiny MCP server that lets your AI agent fetch URLs. Drop-in for Claude, Copilot, whatever speaks MCP over Streamable HTTP.

I built this because I needed my support triage bot to read links people paste into Slack — the built-in tools didn't do it and I didn't want to wait.

## Tools

- `fetch_url(url)` — fetch any URL, returns the text content
- `extract_links(text)` — pull http(s) URLs out of a blob of text

## Run locally

```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

The MCP endpoint is at `/mcp`.

## Notes

no auth, no rate limiting, no nothing. use at your own risk, pr's welcome.
