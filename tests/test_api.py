import sys
from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_mcp import __version__


@pytest.fixture
async def client():
    from steam_mcp.client import close_client, init_client
    from steam_mcp.server import app

    await init_client()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    await close_client()


@pytest.mark.asyncio
async def test_health(client):
    r = await client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_api_status(client):
    r = await client.get("/api/status")
    data = r.json()
    assert data["status"] == "ok"
    assert data["version"] == __version__
    assert data["tool_count"] >= 10


@pytest.mark.asyncio
async def test_well_known_manifest(client):
    r = await client.get("/.well-known/mcp/manifest.json")
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == "steam-mcp"
    assert "mcp" in data
    assert data["mcp"]["http_url"].endswith("/mcp")


@pytest.mark.asyncio
async def test_api_capabilities(client):
    r = await client.get("/api/capabilities")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok"
    assert data["server"]["version"] == __version__
    assert data["tools"]["count"] >= 10
    assert data["endpoints"]["manifest"] == "/.well-known/mcp/manifest.json"


@pytest.mark.asyncio
async def test_llm_models(client):
    r = await client.get("/api/llm/models")
    assert r.status_code == 200
    data = r.json()
    assert "providers" in data
    assert "active" in data


@pytest.mark.asyncio
async def test_store_search_no_key(client):
    r = await client.post(
        "/api/tools/steam_store/call",
        json={"arguments": {"operation": "search", "query": "Godot", "count": 3}},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True
    inner = body["data"]
    assert inner.get("success") is True


@pytest.mark.asyncio
async def test_steam_publish_status(client):
    r = await client.post(
        "/api/tools/steam_publish/call",
        json={"arguments": {"operation": "status"}},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True
    inner = body["data"]
    assert inner.get("success") is True


@pytest.mark.asyncio
async def test_steam_publish_checklist(client):
    r = await client.post(
        "/api/tools/steam_publish/call",
        json={"arguments": {"operation": "checklist"}},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True
    inner = body["data"]
    assert inner.get("success") is True
    assert "ready_for_upload" in inner

    r = await client.post(
        "/api/tools/steam_stats/call",
        json={"arguments": {"operation": "players", "app_id": 440}},
    )
    assert r.status_code == 200
    data = r.json()["data"]
    assert data["success"] is True
    assert data["data"]["player_count"] >= 0


@pytest.mark.asyncio
async def test_request_log_keeps_path_and_status_only(client):
    before = (await client.get("/api/v1/request-log")).json()["count"]
    await client.get("/api/tools/no-such-tool?token=secret")
    await client.get("/health")
    log = (await client.get("/api/v1/request-log")).json()
    assert log["count"] == before + 1
    assert log["requests"][-1] == {"method": "GET", "path": "/api/tools/no-such-tool", "status": 404}


def test_mcp_endpoint_answers_initialize():
    from starlette.testclient import TestClient

    from steam_mcp.server import app

    message = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "test", "version": "1"},
        },
    }
    with TestClient(app) as http:
        r = http.post("/mcp/", json=message, headers={"Accept": "application/json, text/event-stream"})
    assert r.status_code == 200
    assert "Steam-MCP" in r.text
