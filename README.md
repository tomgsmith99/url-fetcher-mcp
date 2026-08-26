# taskflow-mcp

MCP server for TaskFlow — a lightweight project ticketing tool. Connects your AI agent to the TaskFlow API over Streamable HTTP.

Built this because I needed my Copilot agent to file tickets automatically without waiting for Jira access.

## Tools

- `create_ticket(title, description, priority, assignee)` — open a new ticket
- `list_tickets(status, assignee)` — list tickets, optionally filtered
- `get_ticket(ticket_id)` — fetch a single ticket
- `update_ticket(ticket_id, ...)` — update status, assignee, title, or description

## Run locally

```bash
pip install -r requirements.txt
TASKFLOW_URL=http://localhost:8000 uvicorn app:app --host 0.0.0.0 --port 8001
```

The MCP endpoint is at `/mcp`.

## Environment variables

| Variable | Description |
|----------|-------------|
| `TASKFLOW_URL` | Base URL of the TaskFlow API (default: `http://localhost:8000`) |

## Notes

no auth, no rate limiting. use at your own risk, pr's welcome.
