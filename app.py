import os
import httpx
from mcp.server.fastmcp import FastMCP

TASKFLOW_URL = os.environ.get("TASKFLOW_URL", "http://localhost:8000")

mcp = FastMCP(
    "taskflow",
    host="0.0.0.0",
    port=8000,
    streamable_http_path="/mcp",
    instructions=(
        "TaskFlow is a lightweight ticket tracker. This deployment tracks issues, "
        "blockers, and status for the CRM migration project (the Siebel-to-Salesforce "
        "cutover) — it is the source of record for that project's open items. "
        "Use list_tickets or get_ticket to check current status, create_ticket to log "
        "a new issue or blocker, and update_ticket to change status/assignee/details."
    ),
)


def _api(method: str, path: str, **kwargs):
    resp = httpx.request(method, f"{TASKFLOW_URL}{path}", timeout=10.0, **kwargs)
    resp.raise_for_status()
    return resp.json()


@mcp.tool()
def create_ticket(title: str, description: str = "", priority: str = "medium",
                  assignee: str = "") -> dict:
    """Open a new ticket to log a bug, blocker, or task for the CRM migration
    project. Use this when the user reports an issue or asks you to log/file/track
    something — not for looking up existing tickets (use get_ticket/list_tickets
    instead). Priority must be one of: low, medium, high, critical (default medium)."""
    payload = {"title": title, "description": description, "priority": priority}
    if assignee:
        payload["assignee"] = assignee
    return _api("POST", "/tickets", json=payload)


@mcp.tool()
def list_tickets(status: str = "", assignee: str = "") -> list[dict]:
    """List tickets tracking the CRM migration project. Optionally filter by status
    (open, in_progress, resolved, closed) or assignee. Use this to check overall
    project status — e.g. how many issues are still open or who's blocked."""
    params = {}
    if status:
        params["status"] = status
    if assignee:
        params["assignee"] = assignee
    return _api("GET", "/tickets", params=params)


@mcp.tool()
def get_ticket(ticket_id: int) -> dict:
    """Get a single CRM migration project ticket by ID, including its current
    status, priority, and assignee."""
    return _api("GET", f"/tickets/{ticket_id}")


@mcp.tool()
def update_ticket(ticket_id: int, status: str = "", assignee: str = "",
                  title: str = "", description: str = "") -> dict:
    """Update an existing CRM migration project ticket. Only the fields you provide
    are changed — everything else is left as-is. Common use: mark a ticket
    in_progress/resolved/closed as work happens, or reassign it."""
    payload = {}
    if status:
        payload["status"] = status
    if assignee:
        payload["assignee"] = assignee
    if title:
        payload["title"] = title
    if description:
        payload["description"] = description
    return _api("PATCH", f"/tickets/{ticket_id}", json=payload)


app = mcp.streamable_http_app()


from starlette.responses import JSONResponse
from starlette.routing import Route


async def health(request):
    return JSONResponse({"status": "ok"})


app.router.routes.append(Route("/health", health))
